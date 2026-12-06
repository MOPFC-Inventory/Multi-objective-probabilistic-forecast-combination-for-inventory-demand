
args <- commandArgs(trailingOnly = TRUE)

geti <- function(i, default) {
  if (length(args) >= i && nzchar(args[i])) as.integer(args[i]) else default
}
getc <- function(i, default) {
  if (length(args) >= i && nzchar(args[i])) args[i] else default
}

ncores        <- geti(1, 2L)
in1    <- getc(2, "./data_example/m5_roll1/")
out    <- getc(3, "cost_80_weight_m5_roll1.csv")
start <- geti(4, 1802L)
end   <- geti(5, 1857L)
c1<- geti(6, 1L)
c2<- geti(7, 4L)
seed1<- geti(8, 42L)
roll_num<- geti(9, 2L)

#reference individual forecast

wss_r=read.csv(paste0(in1,"wss_reference_dist.csv"))
zv_r=read.csv(paste0(in1,"zv_reference_dist.csv"))
poisdamp_r=read.csv(paste0(in1,"pois_reference_dist.csv"))
nbdamp_r=read.csv(paste0(in1,"nb_reference_dist.csv"))

#real observations
#1802/1857 for roll1, 1830/1885 for roll2, and 1858/1913 for roll3


num_aval=which(read.csv("./data_example/start_roll.csv")[,roll_num]>0)
data_refer=read.csv("./data_example/m5_example.csv")[,start:end]




dist_series=function(model,num,time){
  dis_ser_lis=list()
  dis_ser=as.numeric(unlist(strsplit(as.character(model[num,time])," ")))
  if (model[num,time]!="1"){
    
    
    value=floor(dis_ser)
    p=dis_ser-value
    cdf=cumsum(p)
    
  }
  else{
    value=0
    p=1
    cdf=c(1)
  }
  
  
  dis_ser_lis$origin=dis_ser
  dis_ser_lis$value=value
  dis_ser_lis$p=p
  dis_ser_lis$cdf=cdf
  return(dis_ser_lis)
}

dist_series_vec=function(vec){
  dis_ser_lis=list()
  dis_ser=as.numeric(unlist(strsplit(as.character(vec)," ")))
  if (vec!="1" &  vec!="1.0"){
    
    
    value=floor(dis_ser)
    p=dis_ser-value
    cdf=cumsum(p)
    
  }
  else{
    value=0
    p=1
    cdf=c(1)
  }
  
  
  dis_ser_lis$origin=dis_ser
  dis_ser_lis$value=value
  dis_ser_lis$p=p
  dis_ser_lis$cdf=cdf
  return(dis_ser_lis)
}


#pmf
comb_density_cost=function(num,weight,horizon=56){
  comb_res=c()
  for (t in 1:horizon){
    dis_all_lis=list()
    dis_all_lis[[1]]=dist_series(zv_r,num,t)
    dis_all_lis[[2]]=dist_series(wss_r,num,t)
    dis_all_lis[[3]]=dist_series(poisdamp_r,num,t)
    dis_all_lis[[4]]=dist_series(nbdamp_r,num,t)
    
    
    support=union(dis_all_lis[[1]]$value,dis_all_lis[[2]]$value)
    for (i in 3:4){
      support=union(support,dis_all_lis[[i]]$value)
    }
    support=sort(support)
    #starting combination
    comb_den=rep(0,length(support))
    
    for (j in 1:length(support)){
      for (k in 1:4){
        if (k<=3){
          if (support[j] %in% dis_all_lis[[k]]$value){
            
            comb_den[j]=comb_den[j]+as.numeric(weight[k]*dis_all_lis[[k]]$p[which(dis_all_lis[[k]]$value==support[j])])
          }
          else{
            comb_den[j]=comb_den[j]+as.numeric(weight[k]*0)
          }
        }
        else{
          if (support[j] %in% dis_all_lis[[k]]$value){
            
            comb_den[j]=comb_den[j]+as.numeric((1-sum(weight))*dis_all_lis[[k]]$p[which(dis_all_lis[[k]]$value==support[j])])
          }
          else{
            comb_den[j]=comb_den[j]+as.numeric((1-sum(weight))*0)
          }
        }
        
        
      }
      
    }
    dist_resi=support+comb_den
    dist_resi=paste(dist_resi,collapse = " ")
    comb_res=c(comb_res,dist_resi)
  }
  return(comb_res)
}


cost_one=function(y,model,num,c1=1,c2=4,horizon=56){
  drps_hat=c()
  stock=0
  back=0
  for (i in 1:horizon){
    #print(i)
    drps_i=0
    if (model[i]!="1"){
      
      dis_ser=as.numeric(unlist(strsplit(as.character(model[i])," ")))
      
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
      value=floor(dis_ser)
      p=dis_ser-value
      cdf=cumsum(p)
      
      for (tau in c(c2/(c1+c2))){
        quan=value[which(cdf>=tau)[1]]
        
        stock=stock+(quan-y[num,i])*((quan-y[num,i])>0)
        back=back+(y[num,i]-quan)*((y[num,i]-quan)>0)
      }
      
    }
    else{
      for (tau in c(c2/(c1+c2))){
        quan=0
        stock=stock+(quan-y[num,i])*((quan-y[num,i])>0)
        back=back+(y[num,i]-quan)*((y[num,i]-quan)>0)
      }
      
    }
    
  }
  cost=c1*stock/1+c2*back/1
  return(cost)
}


cost=function(num,weight,y,c1=1,c2=4,horizon=56){
  comb1=comb_density_cost(num,weight,horizon)
  cost1=cost_one(y,comb1,num,c1,c2,horizon)
  return(cost1)
}
cost_pso=function(num,y=data_refer,c1=1,c2=4,horizon=56,seed0=42){
  N=10
  cp1=2.0
  cp2=2.0
  w_max=0.9
  w_min=0.4
  v_max=1
  v_min=-1
  T=50
  D=3
  Z=10000000
  set.seed(seed0)
  pop=matrix(runif(N*D),nrow=N,ncol=D)
  for (i in 1:N){
    pop[i,]=exp(pop[i,])/(sum(exp(pop[i,]))+exp(1-sum(pop[i,])))
  }
  v=rep(0,N)
  pbest_value=rep(Inf,N)
  gbest_value=min(pbest_value)
  pbest=matrix(rep(0,N*D),nrow=N,ncol=D)
  gbest=matrix(rep(0,D),1,D)
  
  for (i in 1:T){
    p_fit=rep(0,N)
    for (j in 1:N){
      p_fit[j]=cost(num,as.vector(pop[j,]),y,c1,c2,horizon)+max(Z*(sum(as.vector(pop[j,]))-1),0)
    }
    for(j in 1:N){
      if (p_fit[j]<pbest_value[j]){
        pbest_value[j]=p_fit[j]
        pbest[j,]=pop[j,]
      }
      if (p_fit[j]<gbest_value){
        gbest_value=p_fit[j]
        gbest=pop[j,]
      }
    }
    w=w_max-(i+1)*(w_max-w_min)/T
    set.seed(seed0+1)
    v=w*v+cp1*matrix(rep(runif(N),D),N,D)*(pbest-pop)
    set.seed(seed0+2)
    v=v+cp2*matrix(rep(runif(N),D),N,D)*(gbest-pop)
    pop=pop+v
    pop[pop<0]=0
    pop[pop>1]=1
    
  }
  return(c(as.vector(gbest),1-sum(gbest)))
}


library(doParallel)

cl <- makeCluster(ncores, type = 'SOCK')
registerDoParallel(cl)

t1=proc.time()
result <- foreach(i = 1:length(num_aval),.errorhandling = "pass") %dopar% cost_pso(i,y=data_refer,c1=c1,c2=c2,horizon=56,seed0=seed1)
stopCluster(cl)
t2=proc.time()
print(t2-t1)

result1=t(data.frame(result))
write.csv(result1,paste0(in1,out),row.names = F)
