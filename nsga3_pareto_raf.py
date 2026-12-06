import numpy as np
import pandas as pd
import json
import argparse

def parse_args():
    p = argparse.ArgumentParser(description="RAF nsga3 pareto")
    p.add_argument("--road", type=str, default=".")
    p.add_argument("--roll", type=str, default="roll1")
    p.add_argument("--tau_sig", type=str, default="80")
    args = p.parse_args()
    return args

args = parse_args()

road = args.road
tau_sig = args.tau_sig
roll = args.roll
range1 = range(3,6)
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


nsga_ideal=pd.read_csv(target_folder+"raf_"+roll+"_eva_result_nsga3c_ideal_tau"+tau_sig+".csv")
nsga_ideal_hs=pd.read_csv(target_folder+"raf_"+roll+"_eva_result_nsga3hs_ideal_tau"+tau_sig+".csv")

sa_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_sa_tau"+tau_sig+".csv")
cost_e_drps0=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_cost42_tau"+tau_sig+".csv")
cost_e_drps1=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_cost4200_tau"+tau_sig+".csv")
cost_e_drps2=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_cost420000_tau"+tau_sig+".csv")
cost_e_drps=(cost_e_drps0+cost_e_drps1+cost_e_drps2)/3

w25_e_drps0=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted25_42_tau"+tau_sig+".csv")
w25_e_drps1=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted25_4200_tau"+tau_sig+".csv")
w25_e_drps2=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted25_420000_tau"+tau_sig+".csv")
w25_e_drps=(w25_e_drps0+w25_e_drps1+w25_e_drps2)/3


w50_e_drps0=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted50_42_tau"+tau_sig+".csv")
w50_e_drps1=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted50_4200_tau"+tau_sig+".csv")
w50_e_drps2=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted50_420000_tau"+tau_sig+".csv")
w50_e_drps=(w50_e_drps0+w50_e_drps1+w50_e_drps2)/3

w75_e_drps0=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted75_42_tau"+tau_sig+".csv")
w75_e_drps1=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted75_4200_tau"+tau_sig+".csv")
w75_e_drps2=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_weighted75_420000_tau"+tau_sig+".csv")
w75_e_drps=(w75_e_drps0+w75_e_drps1+w75_e_drps2)/3

drps_e_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_drps_tau"+tau_sig+".csv")

sa_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_sa_tau"+tau_sig+".csv")
cost_e_cost0=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_cost42_tau"+tau_sig+".csv")
cost_e_cost1=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_cost4200_tau"+tau_sig+".csv")
cost_e_cost2=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_cost420000_tau"+tau_sig+".csv")
cost_e_cost=(cost_e_cost0+cost_e_cost1+cost_e_cost2)/3


w25_e_cost0=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted25_42_tau"+tau_sig+".csv")
w25_e_cost1=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted25_4200_tau"+tau_sig+".csv")
w25_e_cost2=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted25_420000_tau"+tau_sig+".csv")
w25_e_cost=(w25_e_cost0+w25_e_cost1+w25_e_cost2)/3

w50_e_cost0=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted50_42_tau"+tau_sig+".csv")
w50_e_cost1=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted50_4200_tau"+tau_sig+".csv")
w50_e_cost2=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted50_420000_tau"+tau_sig+".csv")
w50_e_cost=(w50_e_cost0+w50_e_cost1+w50_e_cost2)/3

w75_e_cost0=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted75_42_tau"+tau_sig+".csv")
w75_e_cost1=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted75_4200_tau"+tau_sig+".csv")
w75_e_cost2=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_weighted75_420000_tau"+tau_sig+".csv")
w75_e_cost=(w75_e_cost0+w75_e_cost1+w75_e_cost2)/3


drps_e_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_drps_tau"+tau_sig+".csv")

zv_drps_eva=np.mean(zv_e_drps.iloc[:,range1],axis=1)
wss_drps_eva=np.mean(wss_e_drps.iloc[:,range1],axis=1)
pois_drps_eva=np.mean(pois_e_drps.iloc[:,range1],axis=1)
nb_drps_eva=np.mean(nb_e_drps.iloc[:,range1],axis=1)
zv_cost_eva=np.mean(zv_e_cost.iloc[:,range1],axis=1)
wss_cost_eva=np.mean(wss_e_cost.iloc[:,range1],axis=1)
pois_cost_eva=np.mean(pois_e_cost.iloc[:,range1],axis=1)
nb_cost_eva=np.mean(nb_e_cost.iloc[:,range1],axis=1)


sa_drps_eva=np.mean(sa_e_drps.iloc[:,range1],axis=1)
cost_drps_eva=np.mean(cost_e_drps.iloc[:,range1],axis=1)
w25_drps_eva=np.mean(w25_e_drps.iloc[:,range1],axis=1)
w50_drps_eva=np.mean(w50_e_drps.iloc[:,range1],axis=1)
w75_drps_eva=np.mean(w75_e_drps.iloc[:,range1],axis=1)
drps_drps_eva=np.mean(drps_e_drps.iloc[:,range1],axis=1)
sa_cost_eva=np.mean(sa_e_cost.iloc[:,range1],axis=1)
cost_cost_eva=np.mean(cost_e_cost.iloc[:,range1],axis=1)
w25_cost_eva=np.mean(w25_e_cost.iloc[:,range1],axis=1)
w50_cost_eva=np.mean(w50_e_cost.iloc[:,range1],axis=1)
w75_cost_eva=np.mean(w75_e_cost.iloc[:,range1],axis=1)
drps_cost_eva=np.mean(drps_e_cost.iloc[:,range1],axis=1)

def dominates(a, b, atol=1e-12):
    """
    Return True if point a Pareto-dominates point b.
    """
    a=np.asarray(a, dtype=float)
    b=np.asarray(b, dtype=float)

    no_worse=np.all(a <= b + atol)
    strictly_better=np.any(a < b - atol)

    return no_worse and strictly_better

def judge_donimate(a,b):
    if dominates(a,b):
        res=1
    elif dominates(b,a):
        res=-1
    else:
        res=0
    return res

def nondominated_mask(points, atol=1e-12):
    """
    Return Boolean mask for nondominated points.
    """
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
    """
    Clean evaluation-period NSGA candidate objective vectors.
    Parameters
    ----------
    points : array-like, shape (M, J)
    duplicate_decimals : int
        Objective vectors rounded to this precision when detecting
        duplicates.
    atol : float
        Numerical tolerance for Pareto dominance.
    Returns
    -------
    pareto_clean : np.ndarray
        Unique nondominated objective vectors.
    """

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

def compare_one_benchmark(
    pareto_points,
    benchmark,
    objective_names,
    atol=1e-12
):
    """
    Compare one benchmark point with a cleaned Pareto set.
    Returns
    -------
    dict
    """

    P = np.asarray(pareto_points, dtype=float)
    b = np.asarray(benchmark, dtype=float)

    if b.shape != (P.shape[1],):
        raise ValueError(
            "Benchmark dimension does not match Pareto points."
        )

    if len(objective_names) != P.shape[1]:
        raise ValueError(
            "objective_names length does not match objective dimension."
        )
    pareto_dominating_idx = []
    benchmark_dominating_idx = []
    incomparable_idx = []
    for i, p in enumerate(P):
        if dominates(p, b, atol=atol):
            pareto_dominating_idx.append(i)

        elif dominates(b, p, atol=atol):
            benchmark_dominating_idx.append(i)
        else:
            incomparable_idx.append(i)

    result = {
        "pareto_dominates_benchmark":
            int(len(pareto_dominating_idx) > 0),

        "benchmark_dominates_pareto":
            int(len(benchmark_dominating_idx) > 0),

        "mutually_nondominated":
            int(len(incomparable_idx) > 0),

        # Optional counts; useful for diagnostics
        "n_pareto_dominating_points":
            len(pareto_dominating_idx),

        "n_pareto_points_dominated_by_benchmark":
            len(benchmark_dominating_idx),

        "n_mutually_nondominated_points":
            len(incomparable_idx)
    }

    if len(pareto_dominating_idx) > 0:

        P_dom = P[pareto_dominating_idx]
        gains = b - P_dom
        for j, name in enumerate(objective_names):
            result[
                f"Pareto_over_Benchmark_{name}_max_improvement"
            ] = np.max(gains[:, j])

            result[
                f"Pareto_over_Benchmark_{name}_min_improvement"
            ] = np.min(gains[:, j])
    else:
        for name in objective_names:

            result[
                f"Pareto_over_Benchmark_{name}_max_improvement"
            ] = np.nan

            result[
                f"Pareto_over_Benchmark_{name}_min_improvement"
            ] = np.nan

    if len(benchmark_dominating_idx) > 0:

        P_sub = P[benchmark_dominating_idx]
        gains = P_sub - b
        for j, name in enumerate(objective_names):
            result[
                f"Benchmark_over_Pareto_{name}_max_improvement"
            ] = np.max(gains[:, j])

            result[
                f"Benchmark_over_Pareto_{name}_min_improvement"
            ] = np.min(gains[:, j])
    else:
        for name in objective_names:
            result[
                f"Benchmark_over_Pareto_{name}_max_improvement"
            ] = np.nan

            result[
                f"Benchmark_over_Pareto_{name}_min_improvement"
            ] = np.nan
    return result

def evaluate_pareto_vs_benchmarks(
    nsga_points,
    benchmark_dict,
    objective_names,
    series_id=None,
    duplicate_decimals=10,
    atol=1e-12
):
    """
    Parameters
    ----------
    nsga_points : array-like, shape (M, J)
        Evaluation-period objective values of all NSGA-III candidate
        solutions.
    benchmark_dict : dict
    objective_names : list
    series_id : optional
        Identifier of the series.
    Returns
    -------
    one_row_df : pd.DataFrame
        Exactly one row.
    pareto_clean : np.ndarray
        Cleaned evaluation-period Pareto set.
    """

    pareto_clean = clean_nsga_pareto_set(
        nsga_points,
        duplicate_decimals=duplicate_decimals,
        atol=atol
    )

    if pareto_clean.shape[1] != len(objective_names):
        raise ValueError(
            "objective_names length does not match NSGA objective dimension."
        )

    row = {
        "series_id": series_id,
        "n_nsga_input_points": len(nsga_points),
        "n_clean_pareto_points": len(pareto_clean)
    }
    for benchmark_name, benchmark in benchmark_dict.items():

        benchmark = np.asarray(
            benchmark,
            dtype=float
        )

        stats = compare_one_benchmark(
            pareto_points=pareto_clean,
            benchmark=benchmark,
            objective_names=objective_names,
            atol=atol
        )

        # Prefix every output variable with benchmark name
        for key, value in stats.items():
            row[f"{benchmark_name}__{key}"] = value

    # Exactly one row
    one_row_df = pd.DataFrame([row])

    return one_row_df, pareto_clean

#domination relation for nsga-3-c after ideal-point selection
dominiate_sign_wss=[]
dominiate_sign_zv=[]
dominiate_sign_pois=[]
dominiate_sign_nb=[]
dominiate_sign_sa=[]
dominiate_sign_cost=[]
dominiate_sign_w25=[]
dominiate_sign_w50=[]
dominiate_sign_w75=[]
dominiate_sign_drps=[]

for i in range(zv_r_drps.shape[0]):
    dominiate_sign_wss.append(judge_donimate([nsga_ideal.iloc[i,0],nsga_ideal.iloc[i,1]],[wss_drps_eva[i],wss_cost_eva[i]]))
    dominiate_sign_zv.append(judge_donimate([nsga_ideal.iloc[i,0],nsga_ideal.iloc[i,1]],[zv_drps_eva[i],zv_cost_eva[i]]))
    dominiate_sign_pois.append(judge_donimate([nsga_ideal.iloc[i,0],nsga_ideal.iloc[i,1]],[pois_drps_eva[i],pois_cost_eva[i]]))
    dominiate_sign_nb.append(judge_donimate([nsga_ideal.iloc[i,0],nsga_ideal.iloc[i,1]],[nb_drps_eva[i],nb_cost_eva[i]]))
    dominiate_sign_sa.append(judge_donimate([nsga_ideal.iloc[i,0],nsga_ideal.iloc[i,1]],[sa_drps_eva[i],sa_cost_eva[i]]))
    dominiate_sign_cost.append(judge_donimate([nsga_ideal.iloc[i,0],nsga_ideal.iloc[i,1]],[cost_drps_eva[i],cost_cost_eva[i]]))
    dominiate_sign_w25.append(judge_donimate([nsga_ideal.iloc[i,0],nsga_ideal.iloc[i,1]],[w25_drps_eva[i],w25_cost_eva[i]]))
    dominiate_sign_w50.append(judge_donimate([nsga_ideal.iloc[i,0],nsga_ideal.iloc[i,1]],[w50_drps_eva[i],w50_cost_eva[i]]))
    dominiate_sign_w75.append(judge_donimate([nsga_ideal.iloc[i,0],nsga_ideal.iloc[i,1]],[w75_drps_eva[i],w75_cost_eva[i]]))
    dominiate_sign_drps.append(judge_donimate([nsga_ideal.iloc[i,0],nsga_ideal.iloc[i,1]],[drps_drps_eva[i],drps_cost_eva[i]]))

#different states of domination: 1 for dominting, -1 for dominated, and 0 for trade-off
pd.DataFrame(np.array([dominiate_sign_wss,dominiate_sign_zv,dominiate_sign_pois,dominiate_sign_nb,
                       dominiate_sign_sa,dominiate_sign_cost,dominiate_sign_w25,
                       dominiate_sign_w50,dominiate_sign_w75,dominiate_sign_drps
         ]).T).to_csv(target_folder+roll+"ideal_c_dominate"+tau_sig+"_comb.csv",index=None)
res1=np.array([dominiate_sign_wss,dominiate_sign_zv,dominiate_sign_pois,dominiate_sign_nb,
                       dominiate_sign_sa,dominiate_sign_cost,dominiate_sign_w25,
                       dominiate_sign_drps
         ]).T
#three columns means: dominating, dominated, trade-off
pd.DataFrame(np.array([np.mean(res1==1,axis=0).tolist(),np.mean(res1==-1,axis=0).tolist(),np.mean(res1==0,axis=0).tolist()]).T).to_csv(target_folder+roll+"ideal_c_dominate_proportion"+tau_sig+"_comb.csv",index=None)

dominate_sign=pd.read_csv(target_folder+roll+"ideal_c_dominate"+tau_sig+"_comb.csv")

def sta_tradeoff(bench_drps_eva,bench_cost_eva,nsga_ideal,num):
    #res=[]
    trade1=np.where((bench_drps_eva<nsga_ideal.iloc[:,0])&(dominate_sign.iloc[:,num]==0))[0]
    trade2=np.where((bench_drps_eva>nsga_ideal.iloc[:,0])&(dominate_sign.iloc[:,num]==0))[0]
    drps1=np.mean(nsga_ideal.iloc[trade1,0]-bench_drps_eva[trade1])/np.mean(bench_drps_eva[trade1])
    cost1=np.mean(nsga_ideal.iloc[trade1,1]-bench_cost_eva[trade1])/np.mean(bench_cost_eva[trade1])
    drps2=np.mean(nsga_ideal.iloc[trade2,0]-bench_drps_eva[trade2])/np.mean(bench_drps_eva[trade2])
    cost2=np.mean(nsga_ideal.iloc[trade2,1]-bench_cost_eva[trade2])/np.mean(bench_cost_eva[trade2])
    return [trade1.shape[0],trade2.shape[0],drps1,cost1,drps2,cost2]

#comparasion with DRPS-opt and Cost-opt: No. of Cost-min, No. of DRPS-min, change of DRPS of Cost-min, change of Cost of Cost-min,
#change of DRPS of DRPS-min, change of Cost of DRPS-min
trade_lis=[]


trade_lis.append(sta_tradeoff(cost_drps_eva,cost_cost_eva,nsga_ideal,5))

trade_lis.append(sta_tradeoff(drps_drps_eva,drps_cost_eva,nsga_ideal,9))
pd.DataFrame(trade_lis).to_csv(target_folder+roll+"comparasion_drps_cost"+tau_sig+"_comb.csv", index=None)

with open(target_folder+"raf_"+roll+"_eva_result_nsga3c_tau"+tau_sig+".json", "r", encoding="utf-8") as file:
    pset_res_all = json.load(file)

all_rows = []
for i in range(zv_e_drps.shape[0]):
    nsga_lis=[]
    for j in range(len(pset_res_all['drps'][i])):
        nsga_lis.append([np.mean(np.array(pset_res_all['drps'][i])[:,range1],axis=1)[j],
                         np.mean(np.array(pset_res_all['cost'][i])[:,range1],axis=1)[j]])
    nsga_lis=np.array(nsga_lis)
    benchmark_dict={}
    benchmark_dict['wss']=[wss_drps_eva[i],wss_cost_eva[i]]
    benchmark_dict['zv']=[zv_drps_eva[i],zv_cost_eva[i]]
    benchmark_dict['pois']=[pois_drps_eva[i],pois_cost_eva[i]]
    benchmark_dict['nb']=[nb_drps_eva[i],nb_cost_eva[i]]
    benchmark_dict['sa']=[sa_drps_eva[i],sa_cost_eva[i]]
    benchmark_dict['cost']=[cost_drps_eva[i],cost_cost_eva[i]]
    benchmark_dict['w25']=[w25_drps_eva[i],w25_cost_eva[i]]
    benchmark_dict['w50']=[w50_drps_eva[i],w50_cost_eva[i]]
    benchmark_dict['w75']=[w75_drps_eva[i],w75_cost_eva[i]]
    benchmark_dict['drps']=[drps_drps_eva[i],drps_cost_eva[i]]
    row_i, _ = evaluate_pareto_vs_benchmarks(
        nsga_points=nsga_lis,
        benchmark_dict=benchmark_dict,
        objective_names=[
        "DRPS",
        "Cost"
        ],
        series_id=i
    )
    all_rows.append(row_i)
final_df = pd.concat(
    all_rows,
    ignore_index=True
)

#details of Pareto_set
final_df.to_csv(target_folder+"raf"+tau_sig+"_c_"+roll+"_dominate_comb.csv",index=None)

final_lis=[]
for i in range(10):
    final_lis.append([final_df.iloc[:,14*i+3].mean(),final_df.iloc[:,14*i+4].mean(),1-final_df.iloc[:,14*i+3].mean()-final_df.iloc[:,14*i+4].mean()])
#three columns means: dominating, dominated, trade-off
pd.DataFrame(final_lis).to_csv(target_folder+roll+"nsga3_c_dominate_proportion"+tau_sig+"_comb.csv",index=None)

regret_lis=[]
for i in range(zv_e_drps.shape[0]):
    regret_i=[]
    nsga_lis=[]
    for j in range(len(pset_res_all['drps'][i])):
        nsga_lis.append([np.mean(np.array(pset_res_all['drps'][i])[:,3:6],axis=1)[j],
                         np.mean(np.array(pset_res_all['cost'][i])[:,3:6],axis=1)[j]])
    nsga_lis=np.array(nsga_lis)
    pareto_clean = clean_nsga_pareto_set(
        nsga_lis,
        duplicate_decimals=10,
        atol=1e-12
    )
    for j in range(len(pareto_clean)):
        pareto_clean[j][0]=round(pareto_clean[j][0],6)
    ideal=nsga_ideal.iloc[i,0:2]
    regret_i.append(int(np.any(np.all(np.round(pareto_clean,6)== np.round(np.array(ideal),6).reshape(1,-1), axis=1))))
    regret_lis.append(regret_i)
regret_lis=np.array(regret_lis)
#the proportion of the point by ideal point method of nsga3-c in pareto set
print("nsga3-c:")
print(np.mean(regret_lis))

#domination relation for nsga-3-hs after ideal-point selection
dominiate_sign_wss=[]
dominiate_sign_zv=[]
dominiate_sign_pois=[]
dominiate_sign_nb=[]
dominiate_sign_sa=[]
dominiate_sign_cost=[]
dominiate_sign_w25=[]
dominiate_sign_w50=[]
dominiate_sign_w75=[]
dominiate_sign_drps=[]

for i in range(zv_r_drps.shape[0]):
    dominiate_sign_wss.append(judge_donimate([nsga_ideal_hs.iloc[i,0],nsga_ideal_hs.iloc[i,1]],[wss_drps_eva[i],wss_cost_eva[i]]))
    dominiate_sign_zv.append(judge_donimate([nsga_ideal_hs.iloc[i,0],nsga_ideal_hs.iloc[i,1]],[zv_drps_eva[i],zv_cost_eva[i]]))
    dominiate_sign_pois.append(judge_donimate([nsga_ideal_hs.iloc[i,0],nsga_ideal_hs.iloc[i,1]],[pois_drps_eva[i],pois_cost_eva[i]]))
    dominiate_sign_nb.append(judge_donimate([nsga_ideal_hs.iloc[i,0],nsga_ideal_hs.iloc[i,1]],[nb_drps_eva[i],nb_cost_eva[i]]))
    dominiate_sign_sa.append(judge_donimate([nsga_ideal_hs.iloc[i,0],nsga_ideal_hs.iloc[i,1]],[sa_drps_eva[i],sa_cost_eva[i]]))
    dominiate_sign_cost.append(judge_donimate([nsga_ideal_hs.iloc[i,0],nsga_ideal_hs.iloc[i,1]],[cost_drps_eva[i],cost_cost_eva[i]]))
    dominiate_sign_w25.append(judge_donimate([nsga_ideal_hs.iloc[i,0],nsga_ideal_hs.iloc[i,1]],[w25_drps_eva[i],w25_cost_eva[i]]))
    dominiate_sign_w50.append(judge_donimate([nsga_ideal_hs.iloc[i,0],nsga_ideal_hs.iloc[i,1]],[w50_drps_eva[i],w50_cost_eva[i]]))
    dominiate_sign_w75.append(judge_donimate([nsga_ideal_hs.iloc[i,0],nsga_ideal_hs.iloc[i,1]],[w75_drps_eva[i],w75_cost_eva[i]]))
    dominiate_sign_drps.append(judge_donimate([nsga_ideal_hs.iloc[i,0],nsga_ideal_hs.iloc[i,1]],[drps_drps_eva[i],drps_cost_eva[i]]))

#different states of domination: 1 for dominting, -1 for dominated, and 0 for trade-off
pd.DataFrame(np.array([dominiate_sign_wss,dominiate_sign_zv,dominiate_sign_pois,dominiate_sign_nb,
                       dominiate_sign_sa,dominiate_sign_cost,dominiate_sign_w25,
                       dominiate_sign_drps
         ]).T).to_csv(target_folder+roll+"ideal_hs_dominate"+tau_sig+"_comb.csv",index=None)

res1=np.array([dominiate_sign_wss,dominiate_sign_zv,dominiate_sign_pois,dominiate_sign_nb,
                       dominiate_sign_sa,dominiate_sign_cost,dominiate_sign_w25,
                       dominiate_sign_drps
         ]).T
#three columns means: dominating, dominated, trade-off
pd.DataFrame(np.array([np.mean(res1==1,axis=0).tolist(),np.mean(res1==-1,axis=0).tolist(),np.mean(res1==0,axis=0).tolist()]).T).to_csv(target_folder+roll+"ideal_hs_dominate_proportion"+tau_sig+"_comb.csv",index=None)

with open(target_folder+"raf_"+roll+"_eva_result_nsga3hs_tau"+tau_sig+".json", "r", encoding="utf-8") as file:
    pset_res_all = json.load(file)

all_rows = []
for i in range(zv_e_drps.shape[0]):
    nsga_lis=[]
    for j in range(len(pset_res_all['drps'][i])):
        nsga_lis.append([np.mean(np.array(pset_res_all['drps'][i])[:,range1],axis=1)[j],
                         np.mean(np.array(pset_res_all['cost'][i])[:,range1],axis=1)[j]])
    nsga_lis=np.array(nsga_lis)
    benchmark_dict={}
    benchmark_dict['wss']=[wss_drps_eva[i],wss_cost_eva[i]]
    benchmark_dict['zv']=[zv_drps_eva[i],zv_cost_eva[i]]
    benchmark_dict['pois']=[pois_drps_eva[i],pois_cost_eva[i]]
    benchmark_dict['nb']=[nb_drps_eva[i],nb_cost_eva[i]]
    benchmark_dict['sa']=[sa_drps_eva[i],sa_cost_eva[i]]
    benchmark_dict['cost']=[cost_drps_eva[i],cost_cost_eva[i]]
    benchmark_dict['w25']=[w25_drps_eva[i],w25_cost_eva[i]]
    #benchmark_dict['w50']=[w50_drps_eva[i],w50_cost_eva[i]]
    #benchmark_dict['w75']=[w75_drps_eva[i],w75_cost_eva[i]]
    benchmark_dict['drps']=[drps_drps_eva[i],drps_cost_eva[i]]
    row_i, _ = evaluate_pareto_vs_benchmarks(
        nsga_points=nsga_lis,
        benchmark_dict=benchmark_dict,
        objective_names=[
        "DRPS",
        "Cost"
        ],
        series_id=i
    )
    all_rows.append(row_i)
final_df = pd.concat(
    all_rows,
    ignore_index=True
)
final_lis=[]
for i in range(10):
    final_lis.append([final_df.iloc[:,14*i+3].mean(),final_df.iloc[:,14*i+4].mean(),1-final_df.iloc[:,14*i+3].mean()-final_df.iloc[:,14*i+4].mean()])
#three columns means: dominating, dominated, trade-off
pd.DataFrame(final_lis).to_csv(target_folder+roll+"nsga3_hs_dominate_proportion"+tau_sig+"_comb.csv",index=None)

regret_lis=[]
for i in range(zv_e_drps.shape[0]):
    regret_i=[]
    nsga_lis=[]
    for j in range(len(pset_res_all['drps'][i])):
        nsga_lis.append([np.mean(np.array(pset_res_all['drps'][i])[:,3:6],axis=1)[j],
                         np.mean(np.array(pset_res_all['cost'][i])[:,3:6],axis=1)[j]])
    nsga_lis=np.array(nsga_lis)
    pareto_clean = clean_nsga_pareto_set(
        nsga_lis,
        duplicate_decimals=10,
        atol=1e-12
    )
    for j in range(len(pareto_clean)):
        pareto_clean[j][0]=round(pareto_clean[j][0],6)
    ideal=nsga_ideal_hs.iloc[i,0:2]
    regret_i.append(int(np.any(np.all(np.round(pareto_clean,6)== np.round(np.array(ideal),6).reshape(1,-1), axis=1))))
    regret_lis.append(regret_i)
regret_lis=np.array(regret_lis)
#the proportion of the point by ideal point method of nsga3-hs in pareto set
print("nsga3-hs:")
print(np.mean(regret_lis))