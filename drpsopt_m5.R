
args <- commandArgs(trailingOnly = TRUE)

geti <- function(i, default) {
  if (length(args) >= i && nzchar(args[i])) as.integer(args[i]) else default
}
getc <- function(i, default) {
  if (length(args) >= i && nzchar(args[i])) args[i] else default
}

ncores        <- geti(1, 2L)
in1    <- getc(2, "./data_example/m5_roll1/")
out    <- getc(3, "drps_weight_m5_roll1.csv")
start <- geti(4, 1802L)
end   <- geti(5, 1857L)
roll_num<- geti(10, 2L)




#reference individual forecast
wss_r=read.csv(paste0(in1,"wss_reference_dist.csv"))
zv_r=read.csv(paste0(in1,"zv_reference_dist.csv"))
poisdamp_r=read.csv(paste0(in1,"pois_reference_dist.csv"))
nbdamp_r=read.csv(paste0(in1,"nb_reference_dist.csv"))

#real observations
#1802/1857 for roll1, 1830/1885 for roll2, and 1858/1913 for roll3
num_aval=which(read.csv("./data_example/start_roll.csv")[,roll_num]>0)
data_refer=read.csv("./data_example/m5_example.csv")[,start:end]



prob_hat=function(y,model,num,horizon=56){
  p_hat=rep(0,horizon)
  for (i in 1:horizon){
    if (model[num,i]!="1"){
      dis_ser=as.numeric(unlist(strsplit(as.character(model[num,i])," ")))
      value=floor(dis_ser)
      if (value[1]==1 & value[2]==1){
        dis_ser[1]=0.9999999
      }
      if(dis_ser[1]<0){
        dis_ser[1]=0
        if(dis_ser[2]>0.99 & dis_ser[2]<1){
          dis_ser[2]=1
        }
      }
      if (y[num,i] %in% floor(dis_ser)){
        p_hat[i]=dis_ser[which(floor(dis_ser)==y[num,i])]-y[num,i]
      }
      else{
        p_hat[i]=0
      }
    }
    else{
      if (y[num,i]==0){
        p_hat[i]=1
      }
      else{
        p_hat[i]=0
      }
    }
  }
  return(p_hat)
}


drps_correct=function(num,y=data_refer,horizon=56){
  D=matrix(rep(0,4*4),nrow = 4)
  d=rep(0,4)
  for (t in 1:horizon){
    dis_lis=list()
    dis_lis$ori=list()
    dis_lis$value=list()
    dis_lis$p=list()
    dis_lis$cdf=list()
    dis_lis$ori[[1]]=zv_r[num,t]
    dis_lis$ori[[2]]=wss_r[num,t]
    dis_lis$ori[[3]]=poisdamp_r[num,t]
    dis_lis$ori[[4]]=nbdamp_r[num,t]
    M=-1
    for (i in 1:4){
      if (dis_lis$ori[[i]]!="1"){
        dis_ser=as.numeric(unlist(strsplit(as.character(dis_lis$ori[[i]])," ")))
        dis_lis$value[[i]]=floor(dis_ser)
        dis_lis$p[[i]]=dis_ser-dis_lis$value[[i]]
      }
      else{
        dis_lis$value[[i]]=c(0)
        dis_lis$p[[i]]=c(1)
      }
      
      dis_lis$cdf[[i]]=cumsum(dis_lis$p[[i]])
      dis_lis$value[[i]]=c(-1,dis_lis$value[[i]])
      dis_lis$p[[i]]=c(0,dis_lis$p[[i]])
      dis_lis$cdf[[i]]=c(0,dis_lis$cdf[[i]])
      M_temp=max(dis_lis$value[[i]])
      if (M_temp>M){
        M=M_temp
      }
    }
    D_m=matrix(rep(0,4*4),nrow = 4)
    d_m=rep(0,4)
    for (m in 0:(max(M,y[num,t]))){
      p_tm=rep(0,4)
      for (i in 1:4){
        if (m %in% dis_lis$value[[i]]){
          p_tm[i]=dis_lis$cdf[[i]][which(dis_lis$value[[i]]==m)]
        }
        else{
          p_tm[i]=dis_lis$cdf[[i]][which(dis_lis$value[[i]]<=m)[length(which(dis_lis$value[[i]]<=m))]]
        }
      }
      D_m=D_m+2*matrix(p_tm,nrow = 4) %*% t(matrix(p_tm,nrow = 4))
      
      if (m<y[num,t]){
        F_ty=0
      }
      else{
        F_ty=1
      }
      
      d_m=d_m+2*F_ty*p_tm
      
    }
    D=D+D_m
    d=d+d_m
    
  }
  res=list()
  res$D=D/horizon
  res$d=d/horizon
  return(res)
}



drps_adjust=function(weight,num,data=data_refer){
  D_d=drps_correct(num,data)
  D=D_d$D
  d=D_d$d
  res=0.5*matrix(weight,nrow = 1)%*%D%*%matrix(weight,nrow = 4)-matrix(d,nrow = 1)%*%matrix(weight,nrow = 4)
  return(res)
}

drps_gr=function(weight,num,data=data_refer){
  D_d=drps_correct(num,data)
  D=D_d$D
  d=D_d$d
  gr=D%*%matrix(weight,nrow = 4)-d
}

drps_optim=function(num0,data=data_refer){
  res=constrOptim(rep(1,4)/4,drps_adjust,drps_gr,num=num0,ui=rbind(rbind(rep(1,4),rep(-1,4)),diag(rep(1,4))),ci=c(0.9999,-1.0001,rep(0,4)),outer.iterations = 20)$par
  return(res/sum(res))
}




library(doParallel)

cl <- makeCluster(ncores, type = 'SOCK')
registerDoParallel(cl)

t1=proc.time()
result <- foreach(i = 1:length(num_aval),.errorhandling = "pass") %dopar% drps_optim(i)
stopCluster(cl)
t2=proc.time()
print(t2-t1)

result1=t(data.frame(result))
write.csv(result1,paste0(in1,out),row.names = F)