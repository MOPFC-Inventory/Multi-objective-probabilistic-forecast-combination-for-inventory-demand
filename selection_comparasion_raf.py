import numpy as np
import pandas as pd
import json
import argparse

def parse_args():
    p = argparse.ArgumentParser(description="RAF selection")
    p.add_argument("--road", type=str, default=".")
    p.add_argument("--roll", type=str, default="roll1")
    p.add_argument("--tau_sig", type=str, default="80")
    #66/72;72/78;78:84
    p.add_argument("--start", type=int, default=66)
    p.add_argument("--end", type=int, default=72)
    args = p.parse_args()
    return args

args = parse_args()

road = args.road
tau_sig = args.tau_sig
roll = args.roll
range1 = range(args.start, args.end)
target_folder=road+"/data_example/raf_"+roll+"/tau"+tau_sig+"_metric/"

import os
os.makedirs(target_folder, exist_ok=True)
y_eva=pd.read_csv(road+"/data_example/raf_example.csv").iloc[:,range1]

with open(target_folder+"raf_"+roll+"_eva_result_nsga3c_tau"+tau_sig+".json", "r", encoding="utf-8") as file:
    pset_res_all = json.load(file)

# drps-min
ideal_res = []

for i in range(0, y_eva.shape[0]):
    nsga_drps_obj = np.mean(np.array(pset_res_all['drps'][i])[:, 0:3], axis=1)
    nsga_cost_obj = np.mean(np.array(pset_res_all['cost'][i])[:, 0:3], axis=1)

    refine_i = np.argmin(nsga_drps_obj)
    drps_i = np.mean(np.array(pset_res_all['drps'][i])[refine_i, 3:6])
    cost_i = np.mean(np.array(pset_res_all['cost'][i])[refine_i, 3:6])
    invest_i = np.mean(np.array(pset_res_all['investment'][i])[refine_i, 3:6])
    lost_i = np.mean(np.array(pset_res_all['lostsale'][i])[refine_i, 3:6])
    ideal_res.append([drps_i, cost_i, invest_i, lost_i])
pd.DataFrame(np.array(ideal_res)).to_csv(
    target_folder + "raf_" + roll + "_eva_result_nsga3c_drps_tau" + tau_sig + ".csv", index=None)

# cost-min
ideal_res = []
for i in range(0, y_eva.shape[0]):
    nsga_drps_obj = np.mean(np.array(pset_res_all['drps'][i])[:, 0:3], axis=1)
    nsga_cost_obj = np.mean(np.array(pset_res_all['cost'][i])[:, 0:3], axis=1)

    refine_i = np.argmin(nsga_cost_obj)
    drps_i = np.mean(np.array(pset_res_all['drps'][i])[refine_i, 3:6])
    cost_i = np.mean(np.array(pset_res_all['cost'][i])[refine_i, 3:6])
    invest_i = np.mean(np.array(pset_res_all['investment'][i])[refine_i, 3:6])
    lost_i = np.mean(np.array(pset_res_all['lostsale'][i])[refine_i, 3:6])
    ideal_res.append([drps_i, cost_i, invest_i, lost_i])
pd.DataFrame(np.array(ideal_res)).to_csv(
    target_folder + "raf_" + roll + "_eva_result_nsga3c_cost_tau" + tau_sig + ".csv", index=None)

ideal_res=pd.read_csv(target_folder+"raf_"+roll+"_eva_result_nsga3c_ideal_tau"+tau_sig+".csv")
drps_res=pd.read_csv(target_folder+"raf_"+roll+"_eva_result_nsga3c_drps_tau"+tau_sig+".csv")
cost_res=pd.read_csv(target_folder+"raf_"+roll+"_eva_result_nsga3c_cost_tau"+tau_sig+".csv")


def diff_rows(df1: pd.DataFrame, df2: pd.DataFrame):
    a = df1.reset_index(drop=True)
    b = df2.reset_index(drop=True)[a.columns]

    eq = a.eq(b) | (a.isna() & b.isna())
    mask = ~eq.all(axis=1)

    return df1[mask.values], df2[mask.values]

#ideal compared with drps-min
diff_ideal,diff_drps=diff_rows(ideal_res,drps_res)
print(diff_ideal.shape[0]/y_eva.shape[0])
print((diff_drps.iloc[:,0].mean()-diff_ideal.iloc[:,0].mean())/(diff_ideal.iloc[:,0].mean()))
print((diff_drps.iloc[:,1].mean()-diff_ideal.iloc[:,1].mean())/diff_ideal.iloc[:,1].mean())

#ideal compared with cost-min
diff_ideal,diff_cost=diff_rows(ideal_res,cost_res)
print(diff_ideal.shape[0]/y_eva.shape[0])
print((diff_cost.iloc[:,0].mean()-diff_ideal.iloc[:,0].mean())/diff_ideal.iloc[:,0].mean())
print((diff_cost.iloc[:,1].mean()-diff_ideal.iloc[:,1].mean())/diff_ideal.iloc[:,1].mean())

