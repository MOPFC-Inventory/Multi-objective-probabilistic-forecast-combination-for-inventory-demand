import numpy as np
import pandas as pd
import json
import argparse

#roll1:1;roll2:2;roll3:3
def parse_args():
    p = argparse.ArgumentParser(description="M5 evaluation metrics")
    p.add_argument("--road", type=str, default=".")
    p.add_argument("--roll", type=str, default="roll1")
    p.add_argument("--tau_sig", type=str, default="80")
    p.add_argument("--c2_ori", type=int, default=4)
    args = p.parse_args()
    return args


args = parse_args()

road = args.road
tau_sig = args.tau_sig
roll = args.roll



c2_ori=args.c2_ori
target_folder=road+"/data_example/m5_"+roll+"/tau"+tau_sig+"_metric/"

import os
os.makedirs(target_folder, exist_ok=True)

zv_inv=pd.read_csv(target_folder+"m5_"+roll+"_eva_invest_wss_tau"+tau_sig+".csv")
zv_lost=pd.read_csv(target_folder+"m5_"+roll+"_eva_lost_wss_tau"+tau_sig+".csv")
wss_inv=pd.read_csv(target_folder+"m5_"+roll+"_eva_invest_zv_tau"+tau_sig+".csv")
wss_lost=pd.read_csv(target_folder+"m5_"+roll+"_eva_lost_zv_tau"+tau_sig+".csv")
pois_inv=pd.read_csv(target_folder+"m5_"+roll+"_eva_invest_pois_tau"+tau_sig+".csv")
pois_lost=pd.read_csv(target_folder+"m5_"+roll+"_eva_lost_pois_tau"+tau_sig+".csv")
nb_inv=pd.read_csv(target_folder+"m5_"+roll+"_eva_invest_nb_tau"+tau_sig+".csv")
nb_lost=pd.read_csv(target_folder+"m5_"+roll+"_eva_lost_nb_tau"+tau_sig+".csv")

sa_inv=pd.read_csv(target_folder+"m5_"+roll+"_eva_invest_sa_tau"+tau_sig+".csv")
sa_lost=pd.read_csv(target_folder+"m5_"+roll+"_eva_lost_sa_tau"+tau_sig+".csv")
cost_inv=pd.read_csv(target_folder+"m5_"+roll+"_eva_invest_cost_tau"+tau_sig+".csv")
cost_lost=pd.read_csv(target_folder+"m5_"+roll+"_eva_lost_cost_tau"+tau_sig+".csv")
w25_inv=pd.read_csv(target_folder+"m5_"+roll+"_eva_invest_weighted25_tau"+tau_sig+".csv")
w25_lost=pd.read_csv(target_folder+"m5_"+roll+"_eva_lost_weighted25_tau"+tau_sig+".csv")
w50_inv=pd.read_csv(target_folder+"m5_"+roll+"_eva_invest_weighted50_tau"+tau_sig+".csv")
w50_lost=pd.read_csv(target_folder+"m5_"+roll+"_eva_lost_weighted50_tau"+tau_sig+".csv")
w75_inv=pd.read_csv(target_folder+"m5_"+roll+"_eva_invest_weighted75_tau"+tau_sig+".csv")
w75_lost=pd.read_csv(target_folder+"m5_"+roll+"_eva_lost_weighted75_tau"+tau_sig+".csv")
drps_inv=pd.read_csv(target_folder+"m5_"+roll+"_eva_invest_drps_tau"+tau_sig+".csv")
drps_lost=pd.read_csv(target_folder+"roll3_test_lostres_drps_tau"+tau+".csv")
nsga3c_ideal=pd.read_csv(target_folder+"m5_"+roll+"_eva_result_nsga3c_ideal_tau"+tau_sig+".csv")

rate1=1
rate2=1
c1=1*rate1
c2=c2_ori*rate2

wss_cost=np.mean(c1*wss_inv.iloc[:,14:28]+c2*wss_lost.iloc[:,14:28],axis=1)
zv_cost=np.mean(c1*zv_inv.iloc[:,14:28]+c2*zv_lost.iloc[:,14:28],axis=1)
pois_cost=np.mean(c1*pois_inv.iloc[:,14:28]+c2*pois_lost.iloc[:,14:28],axis=1)
nb_cost=np.mean(c1*nb_inv.iloc[:,14:28]+c2*nb_lost.iloc[:,14:28],axis=1)

sa_cost=np.mean(c1*sa_inv.iloc[:,14:28]+c2*sa_lost.iloc[:,14:28],axis=1)
cost_cost=np.mean(c1*cost_inv.iloc[:,14:28]+c2*cost_lost.iloc[:,14:28],axis=1)
w25_cost=np.mean(c1*w25_inv.iloc[:,14:28]+c2*w25_lost.iloc[:,14:28],axis=1)
w50_cost=np.mean(c1*w50_inv.iloc[:,14:28]+c2*w50_lost.iloc[:,14:28],axis=1)
w75_cost=np.mean(c1*w75_inv.iloc[:,14:28]+c2*w75_lost.iloc[:,14:28],axis=1)
drps_cost=np.mean(c1*drps_inv.iloc[:,14:28]+c2*drps_lost.iloc[:,14:28],axis=1)

nsga_cost=c1*nsga3c_ideal.iloc[:,2]+c2*nsga3c_ideal.iloc[:,3]

change0=[(nsga_cost-wss_cost).mean()/wss_cost.mean(),(nsga_cost-zv_cost).mean()/zv_cost.mean(),
        (nsga_cost-pois_cost).mean()/pois_cost.mean(),(nsga_cost-nb_cost).mean()/nb_cost.mean(),
        (nsga_cost-sa_cost).mean()/sa_cost.mean(),(nsga_cost-cost_cost).mean()/cost_cost.mean(),
        (nsga_cost-w25_cost).mean()/w25_cost.mean(),(nsga_cost-w50_cost).mean()/w50_cost.mean(),
        (nsga_cost-w75_cost).mean()/w75_cost.mean(),(nsga_cost-drps_cost).mean()/drps_cost.mean()]

rate1=0.95
rate2=1
c1=1*rate1
c2=c2_ori*rate2

wss_cost=np.mean(c1*wss_inv.iloc[:,14:28]+c2*wss_lost.iloc[:,14:28],axis=1)
zv_cost=np.mean(c1*zv_inv.iloc[:,14:28]+c2*zv_lost.iloc[:,14:28],axis=1)
pois_cost=np.mean(c1*pois_inv.iloc[:,14:28]+c2*pois_lost.iloc[:,14:28],axis=1)
nb_cost=np.mean(c1*nb_inv.iloc[:,14:28]+c2*nb_lost.iloc[:,14:28],axis=1)

sa_cost=np.mean(c1*sa_inv.iloc[:,14:28]+c2*sa_lost.iloc[:,14:28],axis=1)
cost_cost=np.mean(c1*cost_inv.iloc[:,14:28]+c2*cost_lost.iloc[:,14:28],axis=1)
w25_cost=np.mean(c1*w25_inv.iloc[:,14:28]+c2*w25_lost.iloc[:,14:28],axis=1)
w50_cost=np.mean(c1*w50_inv.iloc[:,14:28]+c2*w50_lost.iloc[:,14:28],axis=1)
w75_cost=np.mean(c1*w75_inv.iloc[:,14:28]+c2*w75_lost.iloc[:,14:28],axis=1)
drps_cost=np.mean(c1*drps_inv.iloc[:,14:28]+c2*drps_lost.iloc[:,14:28],axis=1)

nsga_cost=c1*nsga3c_ideal.iloc[:,2]+c2*nsga3c_ideal.iloc[:,3]
ratio1=pd.concat([nsga_cost<=wss_cost,nsga_cost<=zv_cost,nsga_cost<=pois_cost,nsga_cost<=nb_cost,
          nsga_cost<=sa_cost,nsga_cost<=cost_cost,nsga_cost<=w25_cost,nsga_cost<=w50_cost,nsga_cost<=w75_cost,nsga_cost<=drps_cost],
          axis=1).mean()
change1=[(nsga_cost-wss_cost).mean()/wss_cost.mean(),(nsga_cost-zv_cost).mean()/zv_cost.mean(),
        (nsga_cost-pois_cost).mean()/pois_cost.mean(),(nsga_cost-nb_cost).mean()/nb_cost.mean(),
        (nsga_cost-sa_cost).mean()/sa_cost.mean(),(nsga_cost-cost_cost).mean()/cost_cost.mean(),
        (nsga_cost-w25_cost).mean()/w25_cost.mean(),(nsga_cost-w50_cost).mean()/w50_cost.mean(),
        (nsga_cost-w75_cost).mean()/w75_cost.mean(),(nsga_cost-drps_cost).mean()/drps_cost.mean()]

rate1=0.95
rate2=1.05
c1=1*rate1
c2=c2_ori*rate2

wss_cost=np.mean(c1*wss_inv.iloc[:,14:28]+c2*wss_lost.iloc[:,14:28],axis=1)
zv_cost=np.mean(c1*zv_inv.iloc[:,14:28]+c2*zv_lost.iloc[:,14:28],axis=1)
pois_cost=np.mean(c1*pois_inv.iloc[:,14:28]+c2*pois_lost.iloc[:,14:28],axis=1)
nb_cost=np.mean(c1*nb_inv.iloc[:,14:28]+c2*nb_lost.iloc[:,14:28],axis=1)

sa_cost=np.mean(c1*sa_inv.iloc[:,14:28]+c2*sa_lost.iloc[:,14:28],axis=1)
cost_cost=np.mean(c1*cost_inv.iloc[:,14:28]+c2*cost_lost.iloc[:,14:28],axis=1)
w25_cost=np.mean(c1*w25_inv.iloc[:,14:28]+c2*w25_lost.iloc[:,14:28],axis=1)
w50_cost=np.mean(c1*w50_inv.iloc[:,14:28]+c2*w50_lost.iloc[:,14:28],axis=1)
w75_cost=np.mean(c1*w75_inv.iloc[:,14:28]+c2*w75_lost.iloc[:,14:28],axis=1)
drps_cost=np.mean(c1*drps_inv.iloc[:,14:28]+c2*drps_lost.iloc[:,14:28],axis=1)

nsga_cost=c1*nsga3c_ideal.iloc[:,2]+c2*nsga3c_ideal.iloc[:,3]
ratio2=pd.concat([nsga_cost<=wss_cost,nsga_cost<=zv_cost,nsga_cost<=pois_cost,nsga_cost<=nb_cost,
          nsga_cost<=sa_cost,nsga_cost<=cost_cost,nsga_cost<=w25_cost,nsga_cost<=w50_cost,nsga_cost<=w75_cost,nsga_cost<=drps_cost],
          axis=1).mean()
change2=[(nsga_cost-wss_cost).mean()/wss_cost.mean(),(nsga_cost-zv_cost).mean()/zv_cost.mean(),
        (nsga_cost-pois_cost).mean()/pois_cost.mean(),(nsga_cost-nb_cost).mean()/nb_cost.mean(),
        (nsga_cost-sa_cost).mean()/sa_cost.mean(),(nsga_cost-cost_cost).mean()/cost_cost.mean(),
        (nsga_cost-w25_cost).mean()/w25_cost.mean(),(nsga_cost-w50_cost).mean()/w50_cost.mean(),
        (nsga_cost-w75_cost).mean()/w75_cost.mean(),(nsga_cost-drps_cost).mean()/drps_cost.mean()]

rate1=1
rate2=0.95
c1=1*rate1
c2=c2_ori*rate2

wss_cost=np.mean(c1*wss_inv.iloc[:,14:28]+c2*wss_lost.iloc[:,14:28],axis=1)
zv_cost=np.mean(c1*zv_inv.iloc[:,14:28]+c2*zv_lost.iloc[:,14:28],axis=1)
pois_cost=np.mean(c1*pois_inv.iloc[:,14:28]+c2*pois_lost.iloc[:,14:28],axis=1)
nb_cost=np.mean(c1*nb_inv.iloc[:,14:28]+c2*nb_lost.iloc[:,14:28],axis=1)

sa_cost=np.mean(c1*sa_inv.iloc[:,14:28]+c2*sa_lost.iloc[:,14:28],axis=1)
cost_cost=np.mean(c1*cost_inv.iloc[:,14:28]+c2*cost_lost.iloc[:,14:28],axis=1)
w25_cost=np.mean(c1*w25_inv.iloc[:,14:28]+c2*w25_lost.iloc[:,14:28],axis=1)
w50_cost=np.mean(c1*w50_inv.iloc[:,14:28]+c2*w50_lost.iloc[:,14:28],axis=1)
w75_cost=np.mean(c1*w75_inv.iloc[:,14:28]+c2*w75_lost.iloc[:,14:28],axis=1)
drps_cost=np.mean(c1*drps_inv.iloc[:,14:28]+c2*drps_lost.iloc[:,14:28],axis=1)

nsga_cost=c1*nsga3c_ideal.iloc[:,2]+c2*nsga3c_ideal.iloc[:,3]
ratio3=pd.concat([nsga_cost<=wss_cost,nsga_cost<=zv_cost,nsga_cost<=pois_cost,nsga_cost<=nb_cost,
          nsga_cost<=sa_cost,nsga_cost<=cost_cost,nsga_cost<=w25_cost,nsga_cost<=w50_cost,nsga_cost<=w75_cost,nsga_cost<=drps_cost],
          axis=1).mean()
change3=[(nsga_cost-wss_cost).mean()/wss_cost.mean(),(nsga_cost-zv_cost).mean()/zv_cost.mean(),
        (nsga_cost-pois_cost).mean()/pois_cost.mean(),(nsga_cost-nb_cost).mean()/nb_cost.mean(),
        (nsga_cost-sa_cost).mean()/sa_cost.mean(),(nsga_cost-cost_cost).mean()/cost_cost.mean(),
        (nsga_cost-w25_cost).mean()/w25_cost.mean(),(nsga_cost-w50_cost).mean()/w50_cost.mean(),
        (nsga_cost-w75_cost).mean()/w75_cost.mean(),(nsga_cost-drps_cost).mean()/drps_cost.mean()]

rate1=1
rate2=1.05
c1=1*rate1
c2=c2_ori*rate2

wss_cost=np.mean(c1*wss_inv.iloc[:,14:28]+c2*wss_lost.iloc[:,14:28],axis=1)
zv_cost=np.mean(c1*zv_inv.iloc[:,14:28]+c2*zv_lost.iloc[:,14:28],axis=1)
pois_cost=np.mean(c1*pois_inv.iloc[:,14:28]+c2*pois_lost.iloc[:,14:28],axis=1)
nb_cost=np.mean(c1*nb_inv.iloc[:,14:28]+c2*nb_lost.iloc[:,14:28],axis=1)

sa_cost=np.mean(c1*sa_inv.iloc[:,14:28]+c2*sa_lost.iloc[:,14:28],axis=1)
cost_cost=np.mean(c1*cost_inv.iloc[:,14:28]+c2*cost_lost.iloc[:,14:28],axis=1)
w25_cost=np.mean(c1*w25_inv.iloc[:,14:28]+c2*w25_lost.iloc[:,14:28],axis=1)
w50_cost=np.mean(c1*w50_inv.iloc[:,14:28]+c2*w50_lost.iloc[:,14:28],axis=1)
w75_cost=np.mean(c1*w75_inv.iloc[:,14:28]+c2*w75_lost.iloc[:,14:28],axis=1)
drps_cost=np.mean(c1*drps_inv.iloc[:,14:28]+c2*drps_lost.iloc[:,14:28],axis=1)

nsga_cost=c1*nsga3c_ideal.iloc[:,2]+c2*nsga3c_ideal.iloc[:,3]
ratio4=pd.concat([nsga_cost<=wss_cost,nsga_cost<=zv_cost,nsga_cost<=pois_cost,nsga_cost<=nb_cost,
          nsga_cost<=sa_cost,nsga_cost<=cost_cost,nsga_cost<=w25_cost,nsga_cost<=w50_cost,nsga_cost<=w75_cost,nsga_cost<=drps_cost],
          axis=1).mean()
change4=[(nsga_cost-wss_cost).mean()/wss_cost.mean(),(nsga_cost-zv_cost).mean()/zv_cost.mean(),
        (nsga_cost-pois_cost).mean()/pois_cost.mean(),(nsga_cost-nb_cost).mean()/nb_cost.mean(),
        (nsga_cost-sa_cost).mean()/sa_cost.mean(),(nsga_cost-cost_cost).mean()/cost_cost.mean(),
        (nsga_cost-w25_cost).mean()/w25_cost.mean(),(nsga_cost-w50_cost).mean()/w50_cost.mean(),
        (nsga_cost-w75_cost).mean()/w75_cost.mean(),(nsga_cost-drps_cost).mean()/drps_cost.mean()]

rate1=1.05
rate2=0.95
c1=1*rate1
c2=c2_ori*rate2

wss_cost=np.mean(c1*wss_inv.iloc[:,14:28]+c2*wss_lost.iloc[:,14:28],axis=1)
zv_cost=np.mean(c1*zv_inv.iloc[:,14:28]+c2*zv_lost.iloc[:,14:28],axis=1)
pois_cost=np.mean(c1*pois_inv.iloc[:,14:28]+c2*pois_lost.iloc[:,14:28],axis=1)
nb_cost=np.mean(c1*nb_inv.iloc[:,14:28]+c2*nb_lost.iloc[:,14:28],axis=1)

sa_cost=np.mean(c1*sa_inv.iloc[:,14:28]+c2*sa_lost.iloc[:,14:28],axis=1)
cost_cost=np.mean(c1*cost_inv.iloc[:,14:28]+c2*cost_lost.iloc[:,14:28],axis=1)
w25_cost=np.mean(c1*w25_inv.iloc[:,14:28]+c2*w25_lost.iloc[:,14:28],axis=1)
w50_cost=np.mean(c1*w50_inv.iloc[:,14:28]+c2*w50_lost.iloc[:,14:28],axis=1)
w75_cost=np.mean(c1*w75_inv.iloc[:,14:28]+c2*w75_lost.iloc[:,14:28],axis=1)
drps_cost=np.mean(c1*drps_inv.iloc[:,14:28]+c2*drps_lost.iloc[:,14:28],axis=1)

nsga_cost=c1*nsga3c_ideal.iloc[:,2]+c2*nsga3c_ideal.iloc[:,3]
ratio5=pd.concat([nsga_cost<=wss_cost,nsga_cost<=zv_cost,nsga_cost<=pois_cost,nsga_cost<=nb_cost,
          nsga_cost<=sa_cost,nsga_cost<=cost_cost,nsga_cost<=w25_cost,nsga_cost<=w50_cost,nsga_cost<=w75_cost,nsga_cost<=drps_cost],
          axis=1).mean()
change5=[(nsga_cost-wss_cost).mean()/wss_cost.mean(),(nsga_cost-zv_cost).mean()/zv_cost.mean(),
        (nsga_cost-pois_cost).mean()/pois_cost.mean(),(nsga_cost-nb_cost).mean()/nb_cost.mean(),
        (nsga_cost-sa_cost).mean()/sa_cost.mean(),(nsga_cost-cost_cost).mean()/cost_cost.mean(),
        (nsga_cost-w25_cost).mean()/w25_cost.mean(),(nsga_cost-w50_cost).mean()/w50_cost.mean(),
        (nsga_cost-w75_cost).mean()/w75_cost.mean(),(nsga_cost-drps_cost).mean()/drps_cost.mean()]

rate1=1.05
rate2=1
c1=1*rate1
c2=c2_ori*rate2

wss_cost=np.mean(c1*wss_inv.iloc[:,14:28]+c2*wss_lost.iloc[:,14:28],axis=1)
zv_cost=np.mean(c1*zv_inv.iloc[:,14:28]+c2*zv_lost.iloc[:,14:28],axis=1)
pois_cost=np.mean(c1*pois_inv.iloc[:,14:28]+c2*pois_lost.iloc[:,14:28],axis=1)
nb_cost=np.mean(c1*nb_inv.iloc[:,14:28]+c2*nb_lost.iloc[:,14:28],axis=1)

sa_cost=np.mean(c1*sa_inv.iloc[:,14:28]+c2*sa_lost.iloc[:,14:28],axis=1)
cost_cost=np.mean(c1*cost_inv.iloc[:,14:28]+c2*cost_lost.iloc[:,14:28],axis=1)
w25_cost=np.mean(c1*w25_inv.iloc[:,14:28]+c2*w25_lost.iloc[:,14:28],axis=1)
w50_cost=np.mean(c1*w50_inv.iloc[:,14:28]+c2*w50_lost.iloc[:,14:28],axis=1)
w75_cost=np.mean(c1*w75_inv.iloc[:,14:28]+c2*w75_lost.iloc[:,14:28],axis=1)
drps_cost=np.mean(c1*drps_inv.iloc[:,14:28]+c2*drps_lost.iloc[:,14:28],axis=1)

nsga_cost=c1*nsga3c_ideal.iloc[:,2]+c2*nsga3c_ideal.iloc[:,3]
ratio6=pd.concat([nsga_cost<=wss_cost,nsga_cost<=zv_cost,nsga_cost<=pois_cost,nsga_cost<=nb_cost,
          nsga_cost<=sa_cost,nsga_cost<=cost_cost,nsga_cost<=w25_cost,nsga_cost<=w50_cost,nsga_cost<=w75_cost,nsga_cost<=drps_cost],
          axis=1).mean()
change6=[(nsga_cost-wss_cost).mean()/wss_cost.mean(),(nsga_cost-zv_cost).mean()/zv_cost.mean(),
        (nsga_cost-pois_cost).mean()/pois_cost.mean(),(nsga_cost-nb_cost).mean()/nb_cost.mean(),
        (nsga_cost-sa_cost).mean()/sa_cost.mean(),(nsga_cost-cost_cost).mean()/cost_cost.mean(),
        (nsga_cost-w25_cost).mean()/w25_cost.mean(),(nsga_cost-w50_cost).mean()/w50_cost.mean(),
        (nsga_cost-w75_cost).mean()/w75_cost.mean(),(nsga_cost-drps_cost).mean()/drps_cost.mean()]


pd.DataFrame([change0,change1,change2,change3,change4,change5,change6]).T.to_csv(target_folder+roll+"tau_"+tau_sig+"_cost_change_robust.csv",index=None)