import numpy as np
import pandas as pd
import json
from scipy import stats
import argparse

def parse_args():
    p = argparse.ArgumentParser(description="RAF pareto test")
    p.add_argument("--road", type=str, default=".")
    p.add_argument("--tau_sig", type=str, default="80")
    p.add_argument("--nsga_obj", type=str, default="c")
    args = p.parse_args()
    return args


args = parse_args()

road = args.road
tau_sig = args.tau_sig
roll = "roll1"


target_folder=road+"/data_example/raf_"+roll+"/tau"+tau_sig+"_metric/"

import os
os.makedirs(target_folder, exist_ok=True)

zv_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_zv_tau"+tau_sig+".csv")
wss_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_wss_tau"+tau_sig+".csv")
pois_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_pois_tau"+tau_sig+".csv")
nb_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_nb_tau"+tau_sig+".csv")
zv_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_zv_tau"+tau_sig+".csv")
wss_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_wss_tau"+tau_sig+".csv")
pois_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_pois_tau"+tau_sig+".csv")
nb_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_nb_tau"+tau_sig+".csv")


sa_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_sa_tau"+tau_sig+".csv")
cost0_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_cost42_tau"+tau_sig+".csv")
cost1_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_cost4200_tau"+tau_sig+".csv")
cost2_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_cost420000_tau"+tau_sig+".csv")
w25_0_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted25_42_tau"+tau_sig+".csv")
w25_1_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted25_4200_tau"+tau_sig+".csv")
w25_2_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted25_420000_tau"+tau_sig+".csv")
w50_0_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted50_42_tau"+tau_sig+".csv")
w50_1_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted50_4200_tau"+tau_sig+".csv")
w50_2_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted50_420000_tau"+tau_sig+".csv")
w75_0_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted75_42_tau"+tau_sig+".csv")
w75_1_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted75_4200_tau"+tau_sig+".csv")
w75_2_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted75_420000_tau"+tau_sig+".csv")
drps_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_drps_tau"+tau_sig+".csv")

sa_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_sa_tau"+tau_sig+".csv")
cost0_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_cost42_tau"+tau_sig+".csv")
cost1_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_cost4200_tau"+tau_sig+".csv")
cost2_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_cost420000_tau"+tau_sig+".csv")
w25_0_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted25_42_tau"+tau_sig+".csv")
w25_1_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted25_4200_tau"+tau_sig+".csv")
w25_2_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted25_420000_tau"+tau_sig+".csv")
w50_0_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted50_42_tau"+tau_sig+".csv")
w50_1_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted50_4200_tau"+tau_sig+".csv")
w50_2_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted50_420000_tau"+tau_sig+".csv")
w75_0_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted75_42_tau"+tau_sig+".csv")
w75_1_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted75_4200_tau"+tau_sig+".csv")
w75_2_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted75_420000_tau"+tau_sig+".csv")
drps_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_drps_tau"+tau_sig+".csv")

zv_drps_eva=np.mean(zv_e_drps.iloc[:,3:6],axis=1)
wss_drps_eva=np.mean(wss_e_drps.iloc[:,3:6],axis=1)
pois_drps_eva=np.mean(pois_e_drps.iloc[:,3:6],axis=1)
nb_drps_eva=np.mean(nb_e_drps.iloc[:,3:6],axis=1)
zv_cost_eva=np.mean(zv_e_cost.iloc[:,3:6],axis=1)
wss_cost_eva=np.mean(wss_e_cost.iloc[:,3:6],axis=1)
pois_cost_eva=np.mean(pois_e_cost.iloc[:,3:6],axis=1)
nb_cost_eva=np.mean(nb_e_cost.iloc[:,3:6],axis=1)


sa_drps_eva=np.mean(sa_e_drps.iloc[:,3:6],axis=1)

drps_drps_eva=np.mean(drps_e_drps.iloc[:,3:6],axis=1)
sa_cost_eva=np.mean(sa_e_cost.iloc[:,3:6],axis=1)

drps_cost_eva=np.mean(drps_e_cost.iloc[:,3:6],axis=1)

cost0_drps_eva=np.mean(cost0_e_drps.iloc[:,3:6],axis=1)
cost1_drps_eva=np.mean(cost1_e_drps.iloc[:,3:6],axis=1)
cost2_drps_eva=np.mean(cost2_e_drps.iloc[:,3:6],axis=1)
cost0_cost_eva=np.mean(cost0_e_cost.iloc[:,3:6],axis=1)
cost1_cost_eva=np.mean(cost1_e_cost.iloc[:,3:6],axis=1)
cost2_cost_eva=np.mean(cost2_e_cost.iloc[:,3:6],axis=1)
cost_drps_eva=(cost0_drps_eva+cost1_drps_eva+cost2_drps_eva)/3
cost_cost_eva=(cost0_cost_eva+cost1_cost_eva+cost2_cost_eva)/3

w25_0_drps_eva=np.mean(w25_0_e_drps.iloc[:,3:6],axis=1)
w25_1_drps_eva=np.mean(w25_1_e_drps.iloc[:,3:6],axis=1)
w25_2_drps_eva=np.mean(w25_2_e_drps.iloc[:,3:6],axis=1)
w25_0_cost_eva=np.mean(w25_0_e_cost.iloc[:,3:6],axis=1)
w25_1_cost_eva=np.mean(w25_1_e_cost.iloc[:,3:6],axis=1)
w25_2_cost_eva=np.mean(w25_2_e_cost.iloc[:,3:6],axis=1)
w25_drps_eva=(w25_0_drps_eva+w25_1_drps_eva+w25_2_drps_eva)/3
w25_cost_eva=(w25_0_cost_eva+w25_1_cost_eva+w25_2_cost_eva)/3

w50_0_drps_eva=np.mean(w50_0_e_drps.iloc[:,3:6],axis=1)
w50_1_drps_eva=np.mean(w50_1_e_drps.iloc[:,3:6],axis=1)
w50_2_drps_eva=np.mean(w50_2_e_drps.iloc[:,3:6],axis=1)
w50_0_cost_eva=np.mean(w50_0_e_cost.iloc[:,3:6],axis=1)
w50_1_cost_eva=np.mean(w50_1_e_cost.iloc[:,3:6],axis=1)
w50_2_cost_eva=np.mean(w50_2_e_cost.iloc[:,3:6],axis=1)
w50_drps_eva=(w50_0_drps_eva+w50_1_drps_eva+w50_2_drps_eva)/3
w50_cost_eva=(w50_0_cost_eva+w50_1_cost_eva+w50_2_cost_eva)/3

w75_0_drps_eva=np.mean(w75_0_e_drps.iloc[:,3:6],axis=1)
w75_1_drps_eva=np.mean(w75_1_e_drps.iloc[:,3:6],axis=1)
w75_2_drps_eva=np.mean(w75_2_e_drps.iloc[:,3:6],axis=1)
w75_0_cost_eva=np.mean(w75_0_e_cost.iloc[:,3:6],axis=1)
w75_1_cost_eva=np.mean(w75_1_e_cost.iloc[:,3:6],axis=1)
w75_2_cost_eva=np.mean(w75_2_e_cost.iloc[:,3:6],axis=1)
w75_drps_eva=(w75_0_drps_eva+w75_1_drps_eva+w75_2_drps_eva)/3
w75_cost_eva=(w75_0_cost_eva+w75_1_cost_eva+w75_2_cost_eva)/3

benchres_all = pd.concat([wss_drps_eva, wss_cost_eva,zv_drps_eva,zv_cost_eva,pois_drps_eva,pois_cost_eva,
                         nb_drps_eva,nb_cost_eva,sa_drps_eva,sa_cost_eva,cost_drps_eva,cost_cost_eva,
                         w25_drps_eva,w25_cost_eva,w50_drps_eva,w50_cost_eva,w75_drps_eva,w75_cost_eva,
                         drps_drps_eva,drps_cost_eva], axis=1)


def dominates(a, b, atol=1e-12):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)

    no_worse = np.all(a <= b + atol)
    strictly_better = np.any(a < b - atol)

    return no_worse and strictly_better


def nondominated_mask(points, atol=1e-12):
    points = np.asarray(points, dtype=float)
    n = len(points)

    keep = np.ones(n, dtype=bool)

    for i in range(n):
        for j in range(n):
            if i == j:
                continue

            if dominates(points[j], points[i], atol=atol):
                keep[i] = False
                break

    return keep


def clean_nsga_pareto_set(
        points,
        duplicate_decimals=10,
        atol=1e-12
):
    points = np.asarray(points, dtype=float)

    if points.ndim != 2:
        raise ValueError(
            "points must have shape (n_points, n_objectives)."
        )

    if len(points) == 0:
        raise ValueError("NSGA point set is empty.")

    if np.isnan(points).any():
        raise ValueError("NSGA points contain NaN.")

    rounded = np.round(
        points,
        decimals=duplicate_decimals
    )

    _, unique_idx = np.unique(
        rounded,
        axis=0,
        return_index=True
    )

    unique_idx = np.sort(unique_idx)
    unique_points = points[unique_idx]

    nd_mask = nondominated_mask(
        unique_points,
        atol=atol
    )

    pareto_clean = unique_points[nd_mask]

    return pareto_clean

with open(target_folder+"raf_"+roll+"_eva_result_nsga3"+nsga_obj+"_tau"+tau_sig+".json", "r", encoding="utf-8") as file:
    pset_res_all = json.load(file)

dres=pd.read_csv(target_folder+"raf"+tau_sig+"_"+nsga_obj+"_"+roll+"_dominate_comb.csv",index=None)
res_lis=[]
sign_lis=[]
for i in range(dres.shape[0]):
    res_i=[]
    sign_i=[]
    for j in range(10):
        if dres_both.iloc[i,14*j+3]==1:
            sign_i.append(1)
            #drps and cost
            res_i.append(-dres_both.iloc[i,14*j+10])
            res_i.append(-dres_both.iloc[i,14*j+12])
        elif dres_both.iloc[i,14*j+3]!=1 and dres_both.iloc[i,14*j+4]==1:
            sign_i.append(-1)
            #drps and cost
            res_i.append(dres_both.iloc[i,14*j+14])
            res_i.append(dres_both.iloc[i,14*j+16])
        else:
            sign_i.append(0)
            nsga_lis=[]
            for k in range(len(pset_res_all['drps'][i])):
                nsga_lis.append([np.mean(np.array(pset_res_all['drps'][i])[:,3:6],axis=1)[k],
                                 np.mean(np.array(pset_res_all['cost'][i])[:,3:6],axis=1)[k]])
            nsga_lis=np.array(nsga_lis)
            pareto_clean = clean_nsga_pareto_set(
                nsga_lis,
                duplicate_decimals=10,
                atol=1e-12
                )
            nsga_mean=np.mean(pareto_clean,axis=0)
            #drps and cost
            res_i.append(nsga_mean[0]-benchres_all.iloc[i,2*j])
            res_i.append(nsga_mean[1]-benchres_all.iloc[i,2*j+1])
    res_lis.append(res_i)
    sign_lis.append(sign_i)

res_roll1=pd.DataFrame(res_lis)
sign_roll1=pd.DataFrame(sign_lis)

roll="roll2"
target_folder=road+"/data_example/raf_"+roll+"/tau"+tau_sig+"_metric/"

zv_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_zv_tau" + tau_sig + ".csv")
wss_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_wss_tau" + tau_sig + ".csv")
pois_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_pois_tau" + tau_sig + ".csv")
nb_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_nb_tau" + tau_sig + ".csv")
zv_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_zv_tau" + tau_sig + ".csv")
wss_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_wss_tau" + tau_sig + ".csv")
pois_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_pois_tau" + tau_sig + ".csv")
nb_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_nb_tau" + tau_sig + ".csv")

sa_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_sa_tau" + tau_sig + ".csv")
cost0_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_cost42_tau" + tau_sig + ".csv")
cost1_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_cost4200_tau" + tau_sig + ".csv")
cost2_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_cost420000_tau" + tau_sig + ".csv")
w25_0_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted25_42_tau" + tau_sig + ".csv")
w25_1_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted25_4200_tau" + tau_sig + ".csv")
w25_2_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted25_420000_tau" + tau_sig + ".csv")
w50_0_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted50_42_tau" + tau_sig + ".csv")
w50_1_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted50_4200_tau" + tau_sig + ".csv")
w50_2_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted50_420000_tau" + tau_sig + ".csv")
w75_0_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted75_42_tau" + tau_sig + ".csv")
w75_1_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted75_4200_tau" + tau_sig + ".csv")
w75_2_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted75_420000_tau" + tau_sig + ".csv")
drps_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_drps_tau" + tau_sig + ".csv")

sa_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_sa_tau" + tau_sig + ".csv")
cost0_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_cost42_tau" + tau_sig + ".csv")
cost1_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_cost4200_tau" + tau_sig + ".csv")
cost2_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_cost420000_tau" + tau_sig + ".csv")
w25_0_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted25_42_tau" + tau_sig + ".csv")
w25_1_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted25_4200_tau" + tau_sig + ".csv")
w25_2_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted25_420000_tau" + tau_sig + ".csv")
w50_0_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted50_42_tau" + tau_sig + ".csv")
w50_1_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted50_4200_tau" + tau_sig + ".csv")
w50_2_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted50_420000_tau" + tau_sig + ".csv")
w75_0_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted75_42_tau" + tau_sig + ".csv")
w75_1_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted75_4200_tau" + tau_sig + ".csv")
w75_2_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted75_420000_tau" + tau_sig + ".csv")
drps_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_drps_tau" + tau_sig + ".csv")

zv_drps_eva = np.mean(zv_e_drps.iloc[:, 3:6], axis=1)
wss_drps_eva = np.mean(wss_e_drps.iloc[:, 3:6], axis=1)
pois_drps_eva = np.mean(pois_e_drps.iloc[:, 3:6], axis=1)
nb_drps_eva = np.mean(nb_e_drps.iloc[:, 3:6], axis=1)
zv_cost_eva = np.mean(zv_e_cost.iloc[:, 3:6], axis=1)
wss_cost_eva = np.mean(wss_e_cost.iloc[:, 3:6], axis=1)
pois_cost_eva = np.mean(pois_e_cost.iloc[:, 3:6], axis=1)
nb_cost_eva = np.mean(nb_e_cost.iloc[:, 3:6], axis=1)

sa_drps_eva = np.mean(sa_e_drps.iloc[:, 3:6], axis=1)

drps_drps_eva = np.mean(drps_e_drps.iloc[:, 3:6], axis=1)
sa_cost_eva = np.mean(sa_e_cost.iloc[:, 3:6], axis=1)

drps_cost_eva = np.mean(drps_e_cost.iloc[:, 3:6], axis=1)

cost0_drps_eva = np.mean(cost0_e_drps.iloc[:, 3:6], axis=1)
cost1_drps_eva = np.mean(cost1_e_drps.iloc[:, 3:6], axis=1)
cost2_drps_eva = np.mean(cost2_e_drps.iloc[:, 3:6], axis=1)
cost0_cost_eva = np.mean(cost0_e_cost.iloc[:, 3:6], axis=1)
cost1_cost_eva = np.mean(cost1_e_cost.iloc[:, 3:6], axis=1)
cost2_cost_eva = np.mean(cost2_e_cost.iloc[:, 3:6], axis=1)
cost_drps_eva = (cost0_drps_eva + cost1_drps_eva + cost2_drps_eva) / 3
cost_cost_eva = (cost0_cost_eva + cost1_cost_eva + cost2_cost_eva) / 3

w25_0_drps_eva = np.mean(w25_0_e_drps.iloc[:, 3:6], axis=1)
w25_1_drps_eva = np.mean(w25_1_e_drps.iloc[:, 3:6], axis=1)
w25_2_drps_eva = np.mean(w25_2_e_drps.iloc[:, 3:6], axis=1)
w25_0_cost_eva = np.mean(w25_0_e_cost.iloc[:, 3:6], axis=1)
w25_1_cost_eva = np.mean(w25_1_e_cost.iloc[:, 3:6], axis=1)
w25_2_cost_eva = np.mean(w25_2_e_cost.iloc[:, 3:6], axis=1)
w25_drps_eva = (w25_0_drps_eva + w25_1_drps_eva + w25_2_drps_eva) / 3
w25_cost_eva = (w25_0_cost_eva + w25_1_cost_eva + w25_2_cost_eva) / 3

w50_0_drps_eva = np.mean(w50_0_e_drps.iloc[:, 3:6], axis=1)
w50_1_drps_eva = np.mean(w50_1_e_drps.iloc[:, 3:6], axis=1)
w50_2_drps_eva = np.mean(w50_2_e_drps.iloc[:, 3:6], axis=1)
w50_0_cost_eva = np.mean(w50_0_e_cost.iloc[:, 3:6], axis=1)
w50_1_cost_eva = np.mean(w50_1_e_cost.iloc[:, 3:6], axis=1)
w50_2_cost_eva = np.mean(w50_2_e_cost.iloc[:, 3:6], axis=1)
w50_drps_eva = (w50_0_drps_eva + w50_1_drps_eva + w50_2_drps_eva) / 3
w50_cost_eva = (w50_0_cost_eva + w50_1_cost_eva + w50_2_cost_eva) / 3

w75_0_drps_eva = np.mean(w75_0_e_drps.iloc[:, 3:6], axis=1)
w75_1_drps_eva = np.mean(w75_1_e_drps.iloc[:, 3:6], axis=1)
w75_2_drps_eva = np.mean(w75_2_e_drps.iloc[:, 3:6], axis=1)
w75_0_cost_eva = np.mean(w75_0_e_cost.iloc[:, 3:6], axis=1)
w75_1_cost_eva = np.mean(w75_1_e_cost.iloc[:, 3:6], axis=1)
w75_2_cost_eva = np.mean(w75_2_e_cost.iloc[:, 3:6], axis=1)
w75_drps_eva = (w75_0_drps_eva + w75_1_drps_eva + w75_2_drps_eva) / 3
w75_cost_eva = (w75_0_cost_eva + w75_1_cost_eva + w75_2_cost_eva) / 3

benchres_all = pd.concat([wss_drps_eva, wss_cost_eva, zv_drps_eva, zv_cost_eva, pois_drps_eva, pois_cost_eva,
                          nb_drps_eva, nb_cost_eva, sa_drps_eva, sa_cost_eva, cost_drps_eva, cost_cost_eva,
                          w25_drps_eva, w25_cost_eva, w50_drps_eva, w50_cost_eva, w75_drps_eva, w75_cost_eva,
                          drps_drps_eva, drps_cost_eva], axis=1)

with open(target_folder + "raf_" + roll + "_eva_result_nsga3" + nsga_obj + "_tau" + tau_sig + ".json", "r",
          encoding="utf-8") as file:
    pset_res_all = json.load(file)

dres = pd.read_csv(target_folder + "raf" + tau_sig + "_" + nsga_obj + "_" + roll + "_dominate_comb.csv", index=None)
res_lis = []
sign_lis = []
for i in range(dres.shape[0]):
    res_i = []
    sign_i = []
    for j in range(10):
        if dres_both.iloc[i, 14 * j + 3] == 1:
            sign_i.append(1)
            # drps and cost
            res_i.append(-dres_both.iloc[i, 14 * j + 10])
            res_i.append(-dres_both.iloc[i, 14 * j + 12])
        elif dres_both.iloc[i, 14 * j + 3] != 1 and dres_both.iloc[i, 14 * j + 4] == 1:
            sign_i.append(-1)
            # drps and cost
            res_i.append(dres_both.iloc[i, 14 * j + 14])
            res_i.append(dres_both.iloc[i, 14 * j + 16])
        else:
            sign_i.append(0)
            nsga_lis = []
            for k in range(len(pset_res_all['drps'][i])):
                nsga_lis.append([np.mean(np.array(pset_res_all['drps'][i])[:, 3:6], axis=1)[k],
                                 np.mean(np.array(pset_res_all['cost'][i])[:, 3:6], axis=1)[k]])
            nsga_lis = np.array(nsga_lis)
            pareto_clean = clean_nsga_pareto_set(
                nsga_lis,
                duplicate_decimals=10,
                atol=1e-12
            )
            nsga_mean = np.mean(pareto_clean, axis=0)
            # drps and cost
            res_i.append(nsga_mean[0] - benchres_all.iloc[i, 2 * j])
            res_i.append(nsga_mean[1] - benchres_all.iloc[i, 2 * j + 1])
    res_lis.append(res_i)
    sign_lis.append(sign_i)

res_roll2 = pd.DataFrame(res_lis)
sign_roll2 = pd.DataFrame(sign_lis)

roll="roll3"
target_folder=road+"/data_example/raf_"+roll+"/tau"+tau_sig+"_metric/"

zv_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_zv_tau" + tau_sig + ".csv")
wss_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_wss_tau" + tau_sig + ".csv")
pois_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_pois_tau" + tau_sig + ".csv")
nb_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_nb_tau" + tau_sig + ".csv")
zv_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_zv_tau" + tau_sig + ".csv")
wss_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_wss_tau" + tau_sig + ".csv")
pois_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_pois_tau" + tau_sig + ".csv")
nb_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_nb_tau" + tau_sig + ".csv")

sa_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_sa_tau" + tau_sig + ".csv")
cost0_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_cost42_tau" + tau_sig + ".csv")
cost1_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_cost4200_tau" + tau_sig + ".csv")
cost2_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_cost420000_tau" + tau_sig + ".csv")
w25_0_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted25_42_tau" + tau_sig + ".csv")
w25_1_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted25_4200_tau" + tau_sig + ".csv")
w25_2_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted25_420000_tau" + tau_sig + ".csv")
w50_0_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted50_42_tau" + tau_sig + ".csv")
w50_1_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted50_4200_tau" + tau_sig + ".csv")
w50_2_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted50_420000_tau" + tau_sig + ".csv")
w75_0_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted75_42_tau" + tau_sig + ".csv")
w75_1_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted75_4200_tau" + tau_sig + ".csv")
w75_2_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_weighted75_420000_tau" + tau_sig + ".csv")
drps_e_drps = pd.read_csv(target_folder + "raf_" + roll + "_eva_drps_drps_tau" + tau_sig + ".csv")

sa_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_sa_tau" + tau_sig + ".csv")
cost0_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_cost42_tau" + tau_sig + ".csv")
cost1_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_cost4200_tau" + tau_sig + ".csv")
cost2_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_cost420000_tau" + tau_sig + ".csv")
w25_0_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted25_42_tau" + tau_sig + ".csv")
w25_1_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted25_4200_tau" + tau_sig + ".csv")
w25_2_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted25_420000_tau" + tau_sig + ".csv")
w50_0_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted50_42_tau" + tau_sig + ".csv")
w50_1_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted50_4200_tau" + tau_sig + ".csv")
w50_2_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted50_420000_tau" + tau_sig + ".csv")
w75_0_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted75_42_tau" + tau_sig + ".csv")
w75_1_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted75_4200_tau" + tau_sig + ".csv")
w75_2_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_weighted75_420000_tau" + tau_sig + ".csv")
drps_e_cost = pd.read_csv(target_folder + "raf_" + roll + "_eva_cost_drps_tau" + tau_sig + ".csv")

zv_drps_eva = np.mean(zv_e_drps.iloc[:, 3:6], axis=1)
wss_drps_eva = np.mean(wss_e_drps.iloc[:, 3:6], axis=1)
pois_drps_eva = np.mean(pois_e_drps.iloc[:, 3:6], axis=1)
nb_drps_eva = np.mean(nb_e_drps.iloc[:, 3:6], axis=1)
zv_cost_eva = np.mean(zv_e_cost.iloc[:, 3:6], axis=1)
wss_cost_eva = np.mean(wss_e_cost.iloc[:, 3:6], axis=1)
pois_cost_eva = np.mean(pois_e_cost.iloc[:, 3:6], axis=1)
nb_cost_eva = np.mean(nb_e_cost.iloc[:, 3:6], axis=1)

sa_drps_eva = np.mean(sa_e_drps.iloc[:, 3:6], axis=1)

drps_drps_eva = np.mean(drps_e_drps.iloc[:, 3:6], axis=1)
sa_cost_eva = np.mean(sa_e_cost.iloc[:, 3:6], axis=1)

drps_cost_eva = np.mean(drps_e_cost.iloc[:, 3:6], axis=1)

cost0_drps_eva = np.mean(cost0_e_drps.iloc[:, 3:6], axis=1)
cost1_drps_eva = np.mean(cost1_e_drps.iloc[:, 3:6], axis=1)
cost2_drps_eva = np.mean(cost2_e_drps.iloc[:, 3:6], axis=1)
cost0_cost_eva = np.mean(cost0_e_cost.iloc[:, 3:6], axis=1)
cost1_cost_eva = np.mean(cost1_e_cost.iloc[:, 3:6], axis=1)
cost2_cost_eva = np.mean(cost2_e_cost.iloc[:, 3:6], axis=1)
cost_drps_eva = (cost0_drps_eva + cost1_drps_eva + cost2_drps_eva) / 3
cost_cost_eva = (cost0_cost_eva + cost1_cost_eva + cost2_cost_eva) / 3

w25_0_drps_eva = np.mean(w25_0_e_drps.iloc[:, 3:6], axis=1)
w25_1_drps_eva = np.mean(w25_1_e_drps.iloc[:, 3:6], axis=1)
w25_2_drps_eva = np.mean(w25_2_e_drps.iloc[:, 3:6], axis=1)
w25_0_cost_eva = np.mean(w25_0_e_cost.iloc[:, 3:6], axis=1)
w25_1_cost_eva = np.mean(w25_1_e_cost.iloc[:, 3:6], axis=1)
w25_2_cost_eva = np.mean(w25_2_e_cost.iloc[:, 3:6], axis=1)
w25_drps_eva = (w25_0_drps_eva + w25_1_drps_eva + w25_2_drps_eva) / 3
w25_cost_eva = (w25_0_cost_eva + w25_1_cost_eva + w25_2_cost_eva) / 3

w50_0_drps_eva = np.mean(w50_0_e_drps.iloc[:, 3:6], axis=1)
w50_1_drps_eva = np.mean(w50_1_e_drps.iloc[:, 3:6], axis=1)
w50_2_drps_eva = np.mean(w50_2_e_drps.iloc[:, 3:6], axis=1)
w50_0_cost_eva = np.mean(w50_0_e_cost.iloc[:, 3:6], axis=1)
w50_1_cost_eva = np.mean(w50_1_e_cost.iloc[:, 3:6], axis=1)
w50_2_cost_eva = np.mean(w50_2_e_cost.iloc[:, 3:6], axis=1)
w50_drps_eva = (w50_0_drps_eva + w50_1_drps_eva + w50_2_drps_eva) / 3
w50_cost_eva = (w50_0_cost_eva + w50_1_cost_eva + w50_2_cost_eva) / 3

w75_0_drps_eva = np.mean(w75_0_e_drps.iloc[:, 3:6], axis=1)
w75_1_drps_eva = np.mean(w75_1_e_drps.iloc[:, 3:6], axis=1)
w75_2_drps_eva = np.mean(w75_2_e_drps.iloc[:, 3:6], axis=1)
w75_0_cost_eva = np.mean(w75_0_e_cost.iloc[:, 3:6], axis=1)
w75_1_cost_eva = np.mean(w75_1_e_cost.iloc[:, 3:6], axis=1)
w75_2_cost_eva = np.mean(w75_2_e_cost.iloc[:, 3:6], axis=1)
w75_drps_eva = (w75_0_drps_eva + w75_1_drps_eva + w75_2_drps_eva) / 3
w75_cost_eva = (w75_0_cost_eva + w75_1_cost_eva + w75_2_cost_eva) / 3

benchres_all = pd.concat([wss_drps_eva, wss_cost_eva, zv_drps_eva, zv_cost_eva, pois_drps_eva, pois_cost_eva,
                          nb_drps_eva, nb_cost_eva, sa_drps_eva, sa_cost_eva, cost_drps_eva, cost_cost_eva,
                          w25_drps_eva, w25_cost_eva, w50_drps_eva, w50_cost_eva, w75_drps_eva, w75_cost_eva,
                          drps_drps_eva, drps_cost_eva], axis=1)

with open(target_folder + "raf_" + roll + "_eva_result_nsga3" + nsga_obj + "_tau" + tau_sig + ".json", "r",
          encoding="utf-8") as file:
    pset_res_all = json.load(file)

dres = pd.read_csv(target_folder + "raf" + tau_sig + "_" + nsga_obj + "_" + roll + "_dominate_comb.csv", index=None)
res_lis = []
sign_lis = []
for i in range(dres.shape[0]):
    res_i = []
    sign_i = []
    for j in range(10):
        if dres_both.iloc[i, 14 * j + 3] == 1:
            sign_i.append(1)
            # drps and cost
            res_i.append(-dres_both.iloc[i, 14 * j + 10])
            res_i.append(-dres_both.iloc[i, 14 * j + 12])
        elif dres_both.iloc[i, 14 * j + 3] != 1 and dres_both.iloc[i, 14 * j + 4] == 1:
            sign_i.append(-1)
            # drps and cost
            res_i.append(dres_both.iloc[i, 14 * j + 14])
            res_i.append(dres_both.iloc[i, 14 * j + 16])
        else:
            sign_i.append(0)
            nsga_lis = []
            for k in range(len(pset_res_all['drps'][i])):
                nsga_lis.append([np.mean(np.array(pset_res_all['drps'][i])[:, 3:6], axis=1)[k],
                                 np.mean(np.array(pset_res_all['cost'][i])[:, 3:6], axis=1)[k]])
            nsga_lis = np.array(nsga_lis)
            pareto_clean = clean_nsga_pareto_set(
                nsga_lis,
                duplicate_decimals=10,
                atol=1e-12
            )
            nsga_mean = np.mean(pareto_clean, axis=0)
            # drps and cost
            res_i.append(nsga_mean[0] - benchres_all.iloc[i, 2 * j])
            res_i.append(nsga_mean[1] - benchres_all.iloc[i, 2 * j + 1])
    res_lis.append(res_i)
    sign_lis.append(sign_i)

res_roll3 = pd.DataFrame(res_lis)
sign_roll3 = pd.DataFrame(sign_lis)

res_all_roll=pd.concat([res_roll1,res_roll2,res_roll3],axis=0)
sign_all_roll=pd.concat([sign_roll1,sign_roll2,sign_roll3],axis=0)

htest_res = []
for i in range(10):
    htest_i = []
    d = res_all_roll.iloc[:, 2 * i]
    n = d.shape[0]
    alpha = 0.05
    res_t = stats.ttest_1samp(d, popmean=0, alternative='two-sided')
    # print(res_t)
    htest_i.append(res_t[1])
    mean_d = d.mean()
    sd_d = d.std(ddof=1)
    se = sd_d / np.sqrt(n)
    tcrit = stats.t.ppf(1 - alpha / 2, df=n - 1)

    ci_t_low = mean_d - tcrit * se
    ci_t_high = mean_d + tcrit * se
    # print(f"95% CI = [{ci_t_low:.4f}, {ci_t_high:.4f}]")
    htest_i.append(ci_t_low)
    htest_i.append(ci_t_high)

    res_w = stats.wilcoxon(
        res_all_roll.iloc[:, 2 * i],
        alternative='two-sided',
        zero_method='pratt',
        correction=False,
        method='auto'
    )
    htest_i.append(res_w[1])
    # print(res_w)

    d = res_all_roll.iloc[:, 2 * i + 1]
    n = d.shape[0]
    alpha = 0.05
    res_t = stats.ttest_1samp(d, popmean=0, alternative='two-sided')
    # print(res_t)
    htest_i.append(res_t[1])
    mean_d = d.mean()
    sd_d = d.std(ddof=1)
    se = sd_d / np.sqrt(n)
    tcrit = stats.t.ppf(1 - alpha / 2, df=n - 1)

    ci_t_low = mean_d - tcrit * se
    ci_t_high = mean_d + tcrit * se
    # print(f"95% CI = [{ci_t_low:.4f}, {ci_t_high:.4f}]")
    htest_i.append(ci_t_low)
    htest_i.append(ci_t_high)

    res_w = stats.wilcoxon(
        res_all_roll.iloc[:, 2 * i + 1],
        alternative='two-sided',
        zero_method='pratt',
        correction=False,
        method='auto'
    )
    htest_i.append(res_w[1])

    htest_res.append(htest_i)

#p-value of t-test of drps, lower bound of drps, upper bound of drps, p-value of wilcoxon-test of drps,
#p-value of t-test of cost, lower bound of cost, upper bound of cost, p-value of wilcoxon-test of cost
pd.DataFrame(htest_res).to_csv("./data_example/raf_nsga3"+nsga_obj+"_tau"+tau_sig+"_test.csv",index=None)

#mean and median of Pareto sets: mean of drps, mean of cost, median of drps, median of cost
res_mean_median=pd.concat([pd.DataFrame(np.array(res_all_roll.mean()).reshape((10,2))),pd.DataFrame(np.array(res_all_roll.median()).reshape((10,2)))],axis=1)
res_mean_median.to_csv("./data_example/raf_nsga3"+nsga_obj+"_tau"+tau_sig+"_mean_median.csv",index=None)
