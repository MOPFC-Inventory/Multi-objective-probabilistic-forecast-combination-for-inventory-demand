
data0=read.csv("./data_example/m5_example.csv")
start=read.csv("./data_example/start_roll.csv")


args <- commandArgs(trailingOnly = TRUE)

geti <- function(i, default) {
  if (length(args) >= i && nzchar(args[i])) as.integer(args[i]) else default
}
getc <- function(i, default) {
  if (length(args) >= i && nzchar(args[i])) args[i] else default
}

ncores        <- geti(1, 2L)
start_ref  <- geti(2, 1L)
end_ref    <- geti(3, 44L)
out    <- getc(4, "./data_example/m5_roll1/")
start_eval <- geti(5, 1L)
end_eval   <- geti(6, 66L)
roll_num<- geti(7, 2L)

#roll1:2;roll2:3;roll3:4
num_aval=which(read.csv("./data_example/start_roll.csv")[,roll_num]>0)

wss=function(num,data1=data0,start=1,end=1801,horizon=56,seed0=42){
  #horizon=56 for reference data, and horizon=28 for selction and evaluation data.
  #Start and end represent the range of data. In roll1, 1/1801 for forecast of reference data and 1/1857 for 
  #forecast of evaluation data.
  set.seed(seed0)
  col_num=ncol(data1)
  series=data1[num,start:end]
  series=as.vector(t(series))
  
  res=matrix(rep(0,1000*horizon),nrow=1000, ncol=horizon)
  #transfer probability of two states
  trans=as.numeric(series>0)[2:length(series)]+diff(as.numeric(series>0))
  if (sum(series==0)==0){
    p_00=0
    p_01=1
    p_10=0
    p_11=1
  }
  else{
    p_00=sum(trans==0)/(sum(trans==0)+sum(trans==2))
    p_01=sum(trans==2)/(sum(trans==0)+sum(trans==2))
    p_10=sum(trans==-1)/(sum(trans==-1)+sum(trans==1))
    p_11=sum(trans==1)/(sum(trans==-1)+sum(trans==1))
  }
  #non-zero demand
  freq_frame=as.data.frame(table(series))
  if (sum(series==0)==0){
    freq=cumsum(as.vector(freq_frame[1:nrow(freq_frame),2])/sum(series>0))
  }
  else{
    freq=cumsum(as.vector(freq_frame[2:nrow(freq_frame),2])/sum(series>0))
  }
  #forecasting
  for (i in 1:1000){
    
    fore=c(series[length(series)])
    
    for (j in 1:horizon){
      
      if (fore[length(fore)]==0){
        if (runif(1)>p_00){
          #non-zero demand
          judge=as.numeric(freq>runif(1))
          if (sum(series==0)==0){
            
            fore[j]=abs(as.numeric(as.character(freq_frame[which(judge>0)[1],1]))+round(rnorm(1)*sqrt(as.numeric(as.character(freq_frame[which(judge>0)[1],1])))))
          }
          else{
            fore[j]=abs(as.numeric(as.character(freq_frame[(which(judge>0)[1]+1),1]))+round(rnorm(1)*sqrt(as.numeric(as.character(freq_frame[(which(judge>0)[1]+1),1])))))
          }
        }
        else{
          fore[j]=0
        }
      }
      else{
        if (runif(1)>p_10){
          #non-zero demand
          judge=as.numeric(freq>runif(1))
          if (sum(series==0)==0){
            
            
            fore[j]=abs(as.numeric(as.character(freq_frame[which(judge>0)[1],1]))+round(rnorm(1)*sqrt(as.numeric(as.character(freq_frame[which(judge>0)[1],1])))))
          }
          else{
            fore[j]=abs(as.numeric(as.character(freq_frame[(which(judge>0)[1]+1),1]))+round(rnorm(1)*sqrt(as.numeric(as.character(freq_frame[(which(judge>0)[1]+1),1])))))
          }
        }
        else{
          fore[j]=0
        }
      }
      
    }
    
    res[i,]=res[i,]+matrix(as.numeric(fore),nrow = 1)
    
  }
  
  quan_res=matrix(rep(0,horizon*99),nrow = 99,ncol = horizon)
  
  for (i in 1:horizon){
    for (j in 1:99){
      quan_res[j,i]=quan_res[j,i]+quantile(res[,i],0.01*j)
    }
  }
  
  return(as.vector(matrix(quan_res,nrow = 1)))
}

intervals <- function(x){
  y<-c()
  k<-1
  counter<-0
  for (tmp in (1:length(x))){
    if(x[tmp]==0){
      counter<-counter+1
    }else{
      k<-k+1
      y[k]<-counter
      
      counter<-1
    }
  }
  
  y<-y[y>0]
  
  y[is.na(y)]<-1
  y
}


zv=function(num,data1=data0,start=1,end=1801,horizon=56,seed0=42){
  #horizon=56 for reference data, and horizon=28 for selction and evaluation data.
  #Start and end represent the range of data. In roll1, 1/1801 for forecast of reference data and 1/1857 for 
  #forecast of evaluation data.
  set.seed(seed0)
  col_num=ncol(data1)
  series=data1[num,start:end]
  
  series=as.vector(t(series))
  
  res=matrix(rep(0,1000*horizon),nrow=1000, ncol=horizon)
  #count interval
  interval=intervals(series)
  freq_inter_frame=as.data.frame(table(interval))
  freq_inter=cumsum(as.vector(freq_inter_frame[1:nrow(freq_inter_frame),2])/length(interval))
  #count demand
  freq_frame=as.data.frame(table(series))
  if (sum(series==0)==0){
    freq=cumsum(as.vector(freq_frame[1:nrow(freq_frame),2])/sum(series>0))
  }
  else{
    freq=cumsum(as.vector(freq_frame[2:nrow(freq_frame),2])/sum(series>0))
  }
  #forecasting
  for(i in 1:1000){
    fore=rep(0,horizon)
    #location of nonzero forecast
    inter_index=c()
    while (sum(inter_index)<=horizon){
      judge1=as.numeric(freq_inter>runif(1))
      inter_index=c(inter_index,as.numeric(as.character(freq_inter_frame[which(judge1>0)[1],1])))
    }
    if (length(inter_index)>1){
      inter_index=inter_index[1:(length(inter_index)-1)]
      inter_index=cumsum(inter_index)
      #demand estimation
      demand=c()
      for (j in 1:length(inter_index)){
        judge=as.numeric(freq>runif(1))
        if (sum(series==0)==0){
          
          demandi=as.numeric(as.character(freq_frame[which(judge>0)[1],1]))
        }
        else{
          
          demandi=as.numeric(as.character(freq_frame[(which(judge>0)[1]+1),1]))
        }
        demand=c(demand,demandi)
      }
      
      fore[inter_index]=demand
      
      
    }
    else{
      fore=rep(0,horizon)
    }
    
    res[i,]=res[i,]+matrix(fore,nrow = 1)
  }
  quan_res=matrix(rep(0,horizon*99),nrow = 99,ncol = horizon)
  for (i in 1:horizon){
    for (j in 1:99){
      quan_res[j,i]=quan_res[j,i]+quantile(res[,i],0.01*j)
    }
  }
  return(as.vector(matrix(quan_res,nrow = 1)))
}

pmf_one=function(series,horizon=56){
  #horizon=56 for reference data, and horizon=28 for evaluation data.
  #output the pmf. For example, output "0.9,1.1" means the probability of 0 is 0.9 and the probability of 1
  #is 0.1.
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

wss_dist=function(num,data1=data0,start=1,end=1801,horizon=56,seed0=42){
  series1=wss(num,data1,start,end,horizon,seed0)
  return(pmf_one(series1,horizon))
}

zv_dist=function(num,data1=data0,start=1,end=1801,horizon=56,seed0=42){
  series1=zv(num,data1,start,end,horizon,seed0)
  return(pmf_one(series1,horizon))
}



#if more series are required to forecast, use parallel computing to accelerate
#forecast for reference
library(doParallel)

cl <- makeCluster(ncores, type = 'SOCK')
registerDoParallel(cl)
t1=proc.time()
result <- foreach(i = num_aval,.errorhandling = "pass") %dopar% wss_dist(i,data1=data0,start=start_ref,end=end_ref,horizon=56)
stopCluster(cl)
t2=proc.time()
print(t2-t1)
result1=t(data.frame(result))
write.csv(result1,paste0(out,"wss_reference_dist.csv"),row.names = F)

#forecast for evaluation
library(doParallel)

cl <- makeCluster(ncores, type = 'SOCK')
registerDoParallel(cl)
t1=proc.time()
result <- foreach(i = num_aval,.errorhandling = "pass") %dopar% wss_dist(i,data1=data0,start = start_eval, end = end_eval,horizon=28)
stopCluster(cl)
t2=proc.time()
print(t2-t1)
result1=t(data.frame(result))
write.csv(result1,paste0(out,"wss_evaluation_dist.csv"),row.names = F)

#forecast for reference
library(doParallel)

cl <- makeCluster(ncores, type = 'SOCK')
registerDoParallel(cl)
t1=proc.time()
result <- foreach(i = num_aval,.errorhandling = "pass") %dopar% zv_dist(i,data1=data0,start=start_ref,end=end_ref,horizon=56)
stopCluster(cl)
t2=proc.time()
print(t2-t1)
result1=t(data.frame(result))
write.csv(result1,paste0(out,"zv_reference_dist.csv"),row.names = F)

#forecast for evaluation
library(doParallel)

cl <- makeCluster(ncores, type = 'SOCK')
registerDoParallel(cl)
t1=proc.time()
result <- foreach(i = num_aval,.errorhandling = "pass") %dopar% zv_dist(i,data1=data0,start = start_eval, end = end_eval,horizon=28)
stopCluster(cl)
t2=proc.time()
print(t2-t1)
result1=t(data.frame(result))
write.csv(result1,paste0(out,"zv_evaluation_dist.csv"),row.names = F)

