import numpy as np
import pandas as pd
data_m5=pd.read_csv("./data_example/m5_example.csv")

start=[]
for i in range(data_m5.shape[0]):
    start.append(np.where(data_m5.iloc[i,:]>0)[0][0])

roll1=[]
roll2=[]
roll3=[]
for i in range(data_m5.shape[0]):
    if 1941-start[i]>=112+56+28*3:
        roll1.append(1)
    else:
        roll1.append(0)
    if 1941-start[i]>=112+56+28*2:
        roll2.append(1)
    else:
        roll2.append(0)
    if 1941-start[i]>=112+56+28:
        roll3.append(1)
    else:
        roll3.append(0)
pd.DataFrame({'start':start,'roll1':roll1,'roll2':roll2,'roll3':roll3}).to_csv('./data_example/start_roll.csv',index=None)
