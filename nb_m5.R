library(maxLik)

args <- commandArgs(trailingOnly = TRUE)

geti <- function(i, default) {
  if (length(args) >= i && nzchar(args[i])) as.integer(args[i]) else default
}
getc <- function(i, default) {
  if (length(args) >= i && nzchar(args[i])) args[i] else default
}

ncores        <- geti(1, 2L)
start  <- geti(2, 1L)
end    <- geti(3, 1885L)
out    <- getc(4, "./data_example/m5_roll1/")
roll_num<- geti(5, 2L)

#Start and end represent the range of data. 1/1885 represents roll1.

data0=read.csv("./data_example/m5_example.csv")[,start:end]
#roll1:2;roll2:3;roll3:4
num_aval=which(read.csv("./data_example/start_roll.csv")[,roll_num]>0)


log_gamma=function(x){
  
  if (x>=3){
    res=sum(log(seq(x-1,2,-1)))+log(gamma(x%%floor(x)+1))
  }
  else{
    res=log(gamma(x))
  }
  return(res)
}

#negative binomial
log_lik=function(para,data2){
  sum_loglik=0
  
  mu1=data2[1]
  
  for (i in 1:length(data2)){
    if (i==1){
      
      sum_loglik=sum_loglik+log_gamma((para[1]*mu1/(1-para[1])+data2[i]))-log_gamma((para[1]*mu1/(1-para[1])))+
        para[1]*mu1*(log(para[1]+1e-10))/(1-para[1])+data2[i]*log(1-para[1]+1e-10) 
      
      
    }
    else{
      mu=(1-para[2]-para[3])*para[4]+para[2]*mu1+para[3]*data2[i-1]
      
      if (mu <1e-100){
        #avoid zeros
        mu=1e-100
      }
      
      sum_loglik=sum_loglik+log_gamma((para[1]*mu/(1-para[1])+data2[i]))-log_gamma((para[1]*mu/(1-para[1])))+
        para[1]*mu*(log(para[1]+1e-10))/(1-para[1])+data2[i]*log(1-para[1]+1e-10)
      mu1=mu
    }
    
  }
  #print(para)
  return(sum_loglik)
}

para_model=function(num,data1=data0,end1=1801,horizon=56){
  #end1=1801 and horizon=56 for reference data, and end1=1857 horizon=28 for evaluation data.
  A=matrix(c(1,-1,0,0,0,0,0,0,0,1,0,-1,0,0,0,0,1,-1,0,0,1,0,0,0),6,4)
  B=matrix(c(0,1,0,0,0,1),6,1)
  data_ts=as.numeric(data1[num,1:end1])
  para_mle=maxLik::maxLik(log_lik,data2=data_ts+1e-50,start = c(0.5,0.3,0.4,mean(data_ts)),constraints =list(ineqA=A,ineqB=B),method = "BFGS",iterlim=15 )$estimate
  #forecasting
  mu_mat=matrix(rep(0,1000*horizon),1000,horizon)
  for (i in 1:1){
    for (j in 1:horizon){
      if(j==1){
        
        
        mu_j=sum(para_mle[2]^(0:(length(data_ts)-1))*(1-para_mle[2]-para_mle[3])*para_mle[4])+
          para_mle[2]^length(data_ts)*data_ts[1]+sum(para_mle[2]^((length(data_ts)-1):0)*data_ts)*para_mle[3]
        
      }
      else{
        mu_j=(1-para_mle[2]-para_mle[3])*para_mle[4]+para_mle[2]*mu_j+para_mle[3]*data1[num,(end1-1+j)]
      }
      mu_mat[i,j]=mu_j
    }
    
  }
  quan_res=matrix(rep(0,horizon*99),nrow = 99,ncol = horizon)
  for (i in 1:horizon){
    for (j in 1:99){
      quan_res[j,i]=qnbinom(0.01*j,prob=para_mle[1]+1e-10,size=para_mle[1]*mu_mat[1,i]/(1-para_mle[1])+1e-10)
    }
  }
  
  return(as.vector(matrix(quan_res,nrow = 1)))
}

pmf_one=function(series,horizon=56){
  #horizon=56 for reference data, and horizon=28 for evaluation data.
  dis_ser_allt=c()
  for (i in 1:horizon){
    quant=round(sort(series[((i-1)*99+1):((i-1)*99+99)]))
    value_range=unique(quant)
    count=rle(quant)$lengths#count repeated elements and their frequencies
    
    count[length(count)]=count[length(count)]+1#the 100th quantile
    count=count/100#count frequencies
    dis_series=value_range+count
    dis_series=paste(dis_series,collapse = " ")
    dis_ser_allt=c(dis_ser_allt,dis_series)
  }
  return(dis_ser_allt)
}


nb_dist=function(num,data1=data0,end1=1801,horizon=56){
  series1=para_model(num,data1,end1,horizon)
  return(pmf_one(series1,horizon))
}



#forecast for reference
library(doParallel)

cl <- makeCluster(ncores, type = 'SOCK')
registerDoParallel(cl)
t1=proc.time()
result <- foreach(i = num_aval,.errorhandling = "pass") %dopar% nb_dist(i,data1=data0,end1=1801,horizon=56)
stopCluster(cl)
t2=proc.time()
print(t2-t1)
result1=t(data.frame(result))
write.csv(result1,paste0(out,"nb_reference_dist.csv"),row.names = F)

#forecast for evaluation
library(doParallel)

cl <- makeCluster(ncores, type = 'SOCK')
registerDoParallel(cl)
t1=proc.time()
result <- foreach(i = num_aval,.errorhandling = "pass") %dopar% nb_dist(i,data1=data0,end1=1801,horizon=56)
stopCluster(cl)
t2=proc.time()
print(t2-t1)
result1=t(data.frame(result))
write.csv(result1,paste0(out,"nb_evaluation_dist.csv"),row.names = F)
