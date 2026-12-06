import argparse
import numpy as np
import pandas as pd
import json

def parse_args():
    p = argparse.ArgumentParser(description="RAF evaluation metrics")
    p.add_argument("--road", type=str, default=".")
    p.add_argument("--roll", type=str, default="roll1")
    p.add_argument("--tau0", type=float, default=0.8)
    p.add_argument("--tau_sig", type=str, default=None)
    #66/72;72/78;78/84
    p.add_argument("--start", type=int, default=66)
    p.add_argument("--end", type=int, default=72)
    args = p.parse_args()
    if args.tau_sig is None:
        args.tau_sig = str(int(round(args.tau0 * 100)))
    return args


args = parse_args()

road = args.road
tau_sig = args.tau_sig
roll = args.roll
range1 = range(args.start, args.end)
tau0 = args.tau0
target_folder=road+"/data_example/raf_"+roll+"/tau"+tau_sig+"_metric/"

import os
os.makedirs(target_folder, exist_ok=True)

zv_e=pd.read_csv(road+"/data_example/raf_"+roll+"/zv_reference_dist.csv")
wss_e=pd.read_csv(road+"/data_example/raf_"+roll+"/wss_reference_dist.csv")
poisdamp_e=pd.read_csv(road+"/data_example/raf_"+roll+"/pois_reference_dist.csv")
nbdamp_e=pd.read_csv(road+"/data_example/raf_"+roll+"/nb_reference_dist.csv")
#66/72,72/78,78/84
y_eva=pd.read_csv(road+"/data_example/raf_example.csv").iloc[:,range1]



def dist_series(model, num, time):
    dis_ser_lis = model.iloc[num, time].split()
    dis_ser = np.array(list(map(float, dis_ser_lis)))
    if model.iloc[num, time] != '1' and model.iloc[num, time] != '1.0':
        value = np.floor(dis_ser)
        p = dis_ser - value
        cdf = np.cumsum(p)
    else:
        value = np.array([0])
        p = np.array([1])
        cdf = np.array([1])
    return dis_ser, value, p, cdf


def dist_series_one(prob_str):
    dis_ser_lis = prob_str.split()
    dis_ser = np.array(list(map(float, dis_ser_lis)))
    if prob_str != '1' and prob_str != '1.0':
        value = np.floor(dis_ser)
        p = dis_ser - value
        cdf = np.cumsum(p)
    else:
        value = np.array([0])
        p = np.array([1])
        cdf = np.array([1])
    return dis_ser, value, p, cdf


def comb_density(num, weight, horizon=6):
    comb_res = []
    for t in range(horizon):
        dis_ser1, value1, p1, cdf1 = dist_series(zv_e, num, t)
        dis_ser2, value2, p2, cdf2 = dist_series(wss_e, num, t)
        dis_ser3, value3, p3, cdf3 = dist_series(poisdamp_e, num, t)
        dis_ser4, value4, p4, cdf4 = dist_series(nbdamp_e, num, t)

        value_lis = [value1, value2, value3, value4]
        p_lis = [p1, p2, p3, p4]
        support = np.union1d(value1, value2)
        for i in range(2, 4):
            support = np.union1d(support, value_lis[i])
        support.sort()
        comb_den = np.zeros(len(support))

        for j in range(len(support)):

            for k in range(4):
                if k < 3:
                    if support[j] in value_lis[k]:

                        comb_den[j] += weight[k] * p_lis[k][np.where(value_lis[k] == support[j])[0][0]]
                    else:

                        comb_den[j] += 0
                else:

                    if support[j] in value_lis[k]:
                        comb_den[j] += (1 - np.sum(weight)) * p_lis[k][np.where(value_lis[k] == support[j])[0]]
                    else:
                        comb_den[j] += 0

        dist_resi = support + comb_den
        dist_resi = ' '.join(list(map(str, dist_resi.tolist())))
        comb_res.append(dist_resi)
    return comb_res


def drps_one(y, num, prob_lis, horizon=6):
    # drps_hat=0
    drps_hat = []
    for i in range(horizon):
        drps_i = 0
        dis_ser_i, value_i, p_i, cdf_i = dist_series_one(prob_lis[i])
        for m in range(0, max(int(np.max(value_i)), y.iloc[num, i])):
            if m in value_i:
                if len(cdf_i[np.where(value_i == m)[0]]) > 1:
                    drps_i = 10000
                else:
                    drps_i = drps_i + (cdf_i[np.where(value_i == m)[0]] - (m >= y.iloc[num, i])) ** 2
            else:
                if m > np.max(value_i):
                    drps_i += (1 - (m >= y.iloc[num, i])) ** 2
                elif m < np.min(value_i):
                    # drps_i+=0
                    drps_i += (0 - (m >= y.iloc[num, i])) ** 2
                else:
                    # print(np.where(value_i<=m)[0])
                    drps_i += (cdf_i[np.where(value_i <= m)[0][-1]] - (m >= y.iloc[num, i])) ** 2
        drps_i = float(drps_i)
        # drps_hat+=drps_i/horizon
        drps_hat.append(drps_i)
    return drps_hat


def stock_cost(y, num, tau, prob_lis, horizon=6):
    # investment_hat=0
    investment_hat = []
    # lost_hat=0
    lost_hat = []
    cost = []
    stock = 0
    c_inventory = 1
    c_lost = c_inventory * tau / (1 - tau)
    for i in range(horizon):
        dis_ser_i, value_i, p_i, cdf_i = dist_series_one(prob_lis[i])
        # print(value_i)
        # print(p_i)
        # print(cdf_i)
        q = value_i[np.where(cdf_i >= tau)[0][0]]
        if stock < q:
            stock = q

        invest_i = max(stock - y.iloc[num, i], 0)
        lost_i = max(y.iloc[num, i] - stock, 0)
        if stock - y.iloc[num, i] < 0:
            stock = 0
        else:
            stock -= y.iloc[num, i]


        investment_hat.append(invest_i)
        lost_hat.append(lost_i)
        cost.append(c_inventory * invest_i + c_lost * lost_i)

    return cost, investment_hat, lost_hat


def cal(method, y=y_eva, tau=tau0):
    drps_res = []
    cost_res = []
    invest_res = []
    lost_res = []
    for i in range(0, y.shape[0]):
        method_i = method.iloc[i, :].tolist()
        drps_i = drps_one(y, i, method_i)
        cost_i, investment_i, lost_sale_i = stock_cost(y, i, tau, method_i)

        drps_res.append(drps_i)
        cost_res.append(cost_i)
        invest_res.append(investment_i)
        lost_res.append(lost_sale_i)
    return drps_res, cost_res, invest_res, lost_res

#calculate the metrics of individual methods
wss_drps,wss_cost,wss_invest,wss_lost=cal(wss_e)
zv_drps,zv_cost,zv_invest,zv_lost=cal(zv_e)
pois_drps,pois_cost,pois_invest,pois_lost=cal(wss_e)
nb_drps,nb_cost,nb_invest,nb_lost=cal(wss_e)


pd.DataFrame(np.array(wss_drps)).to_csv(target_folder+"raf_"+roll+"_eva_drps_wss_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(wss_cost)).to_csv(target_folder+"raf_"+roll+"_eva_cost_wss_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(wss_invest)).to_csv(target_folder+"raf_"+roll+"_eva_invest_wss_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(wss_lost)).to_csv(target_folder+"raf_"+roll+"_eva_lost_wss_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(zv_drps)).to_csv(target_folder+"raf_"+roll+"_eva_drps_zv_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(zv_cost)).to_csv(target_folder+"raf_"+roll+"_eva_cost_zv_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(zv_invest)).to_csv(target_folder+"raf_"+roll+"_eva_invest_zv_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(zv_lost)).to_csv(target_folder+"raf_"+roll+"_eva_lost_zv_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(pois_drps)).to_csv(target_folder+"raf_"+roll+"_eva_drps_pois_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(pois_cost)).to_csv(target_folder+"raf_"+roll+"_eva_cost_pois_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(pois_invest)).to_csv(target_folder+"raf_"+roll+"_eva_invest_pois_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(pois_lost)).to_csv(target_folder+"raf_"+roll+"_eva_lost_pois_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(nb_drps)).to_csv(target_folder+"raf_"+roll+"_eva_drps_nb_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(nb_cost)).to_csv(target_folder+"raf_"+roll+"_eva_cost_nb_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(nb_invest)).to_csv(target_folder+"raf_"+roll+"_eva_invest_nb_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(nb_lost)).to_csv(target_folder+"raf_"+roll+"_eva_lost_nb_tau"+tau_sig+".csv",index=None)

drps_weight=pd.read_csv(road+"/data_example/raf_"+roll+"/drps_weight_raf_"+roll+".csv")
weighted25_weight0=pd.read_csv(road+"/data_example/raf_"+roll+"/weighted_drps25_"+tau_sig+"_weight_raf_"+roll+"_seed42.csv")
weighted50_weight0=pd.read_csv(road+"/data_example/raf_"+roll+"/weighted_drps50_"+tau_sig+"_weight_raf_"+roll+"_seed42.csv")
weighted75_weight0=pd.read_csv(road+"/data_example/raf_"+roll+"/weighted_drps75_"+tau_sig+"_weight_raf_"+roll+"_seed42.csv")
weighted25_weight1=pd.read_csv(road+"/data_example/raf_"+roll+"/weighted_drps25_"+tau_sig+"_weight_raf_"+roll+"_seed4200.csv")
weighted50_weight1=pd.read_csv(road+"/data_example/raf_"+roll+"/weighted_drps50_"+tau_sig+"_weight_raf_"+roll+"_seed4200.csv")
weighted75_weight1=pd.read_csv(road+"/data_example/raf_"+roll+"/weighted_drps75_"+tau_sig+"_weight_raf_"+roll+"_seed4200.csv")
weighted25_weight2=pd.read_csv(road+"/data_example/raf_"+roll+"/weighted_drps25_"+tau_sig+"_weight_raf_"+roll+"_seed420000.csv")
weighted50_weight2=pd.read_csv(road+"/data_example/raf_"+roll+"/weighted_drps50_"+tau_sig+"_weight_raf_"+roll+"_seed420000.csv")
weighted75_weight2=pd.read_csv(road+"/data_example/raf_"+roll+"/weighted_drps75_"+tau_sig+"_weight_raf_"+roll+"_seed420000.csv")
cost_weight0=pd.read_csv(road+"/data_example/raf_"+roll+"/cost_"+tau_sig+"_weight_raf_"+roll+"_seed42.csv")
cost_weight1=pd.read_csv(road+"/data_example/raf_"+roll+"/cost_"+tau_sig+"_weight_raf_"+roll+"_seed4200.csv")
cost_weight2=pd.read_csv(road+"/data_example/raf_"+roll+"/cost_"+tau_sig+"_weight_raf_"+roll+"_seed420000.csv")


def cal_comb(weight, y=y_eva, tau=tau0):
    # metrics of combinations
    drps_res = []
    cost_res = []
    invest_res = []
    lost_res = []
    for i in range(0, y.shape[0]):
        weight_i = weight.iloc[i, :]
        method_i = comb_density(i, weight_i)
        for j in range(len(method_i)):
            if method_i[j].split(" ")[0] == "1.0":
                method_i[j] = "1.0"
        drps_i = drps_one(y, i, method_i)
        cost_i, investment_i, lost_sale_i = stock_cost(y, i, tau, method_i)

        drps_res.append(drps_i)
        cost_res.append(cost_i)
        invest_res.append(investment_i)
        lost_res.append(lost_sale_i)
    return drps_res, cost_res, invest_res, lost_res

#calculate the metrics of benchmark combination methods
sa_drps,sa_cost,sa_invest,sa_lost=cal_comb(pd.DataFrame([[0.25,0.25,0.25] for i in range(y_eva.shape[0])]))
drps_drps,drps_cost,drps_invest,drps_lost=cal_comb(drps_weight.iloc[:,0:3])
weighted25_drps0,weighted25_cost0,weighted25_invest0,weighted25_lost0=cal_comb(weighted25_weight0.iloc[:,0:3])
weighted50_drps0,weighted50_cost0,weighted50_invest0,weighted50_lost0=cal_comb(weighted50_weight0.iloc[:,0:3])
weighted75_drps0,weighted75_cost0,weighted75_invest0,weighted75_lost0=cal_comb(weighted75_weight0.iloc[:,0:3])
weighted25_drps1,weighted25_cost1,weighted25_invest1,weighted25_lost1=cal_comb(weighted25_weight1.iloc[:,0:3])
weighted50_drps1,weighted50_cost1,weighted50_invest1,weighted50_lost1=cal_comb(weighted50_weight1.iloc[:,0:3])
weighted75_drps1,weighted75_cost1,weighted75_invest1,weighted75_lost1=cal_comb(weighted75_weight1.iloc[:,0:3])
weighted25_drps2,weighted25_cost2,weighted25_invest2,weighted25_lost2=cal_comb(weighted25_weight2.iloc[:,0:3])
weighted50_drps2,weighted50_cost2,weighted50_invest2,weighted50_lost2=cal_comb(weighted50_weight2.iloc[:,0:3])
weighted75_drps2,weighted75_cost2,weighted75_invest2,weighted75_lost2=cal_comb(weighted75_weight2.iloc[:,0:3])
cost_drps0,cost_cost0,cost_invest0,cost_lost0=cal_comb(cost_weight0.iloc[:,0:3])
cost_drps1,cost_cost1,cost_invest1,cost_lost1=cal_comb(cost_weight1.iloc[:,0:3])
cost_drps2,cost_cost2,cost_invest2,cost_lost2=cal_comb(cost_weight2.iloc[:,0:3])



pd.DataFrame(np.array(sa_drps)).to_csv(target_folder+"raf_"+roll+"_eva_drps_sa_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(sa_cost)).to_csv(target_folder+"raf_"+roll+"_eva_cost_sa_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(sa_invest)).to_csv(target_folder+"raf_"+roll+"_eva_invest_sa_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(sa_lost)).to_csv(target_folder+"raf_"+roll+"_eva_lost_sa_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(drps_drps)).to_csv(target_folder+"raf_"+roll+"_eva_drps_drps_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(drps_cost)).to_csv(target_folder+"raf_"+roll+"_eva_cost_drps_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(drps_invest)).to_csv(target_folder+"raf_"+roll+"_eva_invest_drps_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(drps_lost)).to_csv(target_folder+"raf_"+roll+"_eva_lost_drps_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(weighted25_drps0)).to_csv(target_folder+"raf_"+roll+"_eva_drps_weighted25_42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted25_cost0)).to_csv(target_folder+"raf_"+roll+"_eva_cost_weighted25_42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted25_invest0)).to_csv(target_folder+"raf_"+roll+"_eva_invest_weighted25_42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted25_lost0)).to_csv(target_folder+"raf_"+roll+"_eva_lost_weighted25_42_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(weighted25_drps1)).to_csv(target_folder+"raf_"+roll+"_eva_drps_weighted25_4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted25_cost1)).to_csv(target_folder+"raf_"+roll+"_eva_cost_weighted25_4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted25_invest1)).to_csv(target_folder+"raf_"+roll+"_eva_invest_weighted25_4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted25_lost1)).to_csv(target_folder+"raf_"+roll+"_eva_lost_weighted25_4200_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(weighted25_drps2)).to_csv(target_folder+"raf_"+roll+"_eva_drps_weighted25_420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted25_cost2)).to_csv(target_folder+"raf_"+roll+"_eva_cost_weighted25_420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted25_invest2)).to_csv(target_folder+"raf_"+roll+"_eva_invest_weighted25_420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted25_lost2)).to_csv(target_folder+"raf_"+roll+"_eva_lost_weighted25_420000_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(weighted50_drps0)).to_csv(target_folder+"raf_"+roll+"_eva_drps_weighted50_42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted50_cost0)).to_csv(target_folder+"raf_"+roll+"_eva_cost_weighted50_42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted50_invest0)).to_csv(target_folder+"raf_"+roll+"_eva_invest_weighted50_42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted50_lost0)).to_csv(target_folder+"raf_"+roll+"_eva_lost_weighted50_42_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(weighted50_drps1)).to_csv(target_folder+"raf_"+roll+"_eva_drps_weighted50_4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted50_cost1)).to_csv(target_folder+"raf_"+roll+"_eva_cost_weighted50_4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted50_invest1)).to_csv(target_folder+"raf_"+roll+"_eva_invest_weighted50_4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted50_lost1)).to_csv(target_folder+"raf_"+roll+"_eva_lost_weighted50_4200_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(weighted50_drps2)).to_csv(target_folder+"raf_"+roll+"_eva_drps_weighted50_420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted50_cost2)).to_csv(target_folder+"raf_"+roll+"_eva_cost_weighted50_420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted50_invest2)).to_csv(target_folder+"raf_"+roll+"_eva_invest_weighted50_420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted50_lost2)).to_csv(target_folder+"raf_"+roll+"_eva_lost_weighted50_420000_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(weighted75_drps0)).to_csv(target_folder+"raf_"+roll+"_eva_drps_weighted75_42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted75_cost0)).to_csv(target_folder+"raf_"+roll+"_eva_cost_weighted75_42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted75_invest0)).to_csv(target_folder+"raf_"+roll+"_eva_invest_weighted75_42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted75_lost0)).to_csv(target_folder+"raf_"+roll+"_eva_lost_weighted75_42_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(weighted75_drps1)).to_csv(target_folder+"raf_"+roll+"_eva_drps_weighted75_4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted75_cost1)).to_csv(target_folder+"raf_"+roll+"_eva_cost_weighted75_4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted75_invest1)).to_csv(target_folder+"raf_"+roll+"_eva_invest_weighted75_4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted75_lost1)).to_csv(target_folder+"raf_"+roll+"_eva_lost_weighted75_4200_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(weighted75_drps2)).to_csv(target_folder+"raf_"+roll+"_eva_drps_weighted75_420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted75_cost2)).to_csv(target_folder+"raf_"+roll+"_eva_cost_weighted75_420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted75_invest2)).to_csv(target_folder+"raf_"+roll+"_eva_invest_weighted75_420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(weighted75_lost2)).to_csv(target_folder+"raf_"+roll+"_eva_lost_weighted75_420000_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(cost_drps0)).to_csv(target_folder+"raf_"+roll+"_eva_drps_cost42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(cost_cost0)).to_csv(target_folder+"raf_"+roll+"_eva_cost_cost42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(cost_invest0)).to_csv(target_folder+"raf_"+roll+"_eva_invest_cost42_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(cost_lost0)).to_csv(target_folder+"raf_"+roll+"_eva_lost_cost42_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(cost_drps1)).to_csv(target_folder+"raf_"+roll+"_eva_drps_cost4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(cost_cost1)).to_csv(target_folder+"raf_"+roll+"_eva_cost_cost4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(cost_invest1)).to_csv(target_folder+"raf_"+roll+"_eva_invest_cost4200_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(cost_lost1)).to_csv(target_folder+"raf_"+roll+"_eva_lost_cost4200_tau"+tau_sig+".csv",index=None)

pd.DataFrame(np.array(cost_drps2)).to_csv(target_folder+"raf_"+roll+"_eva_drps_cost420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(cost_cost2)).to_csv(target_folder+"raf_"+roll+"_eva_cost_cost420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(cost_invest2)).to_csv(target_folder+"raf_"+roll+"_eva_invest_cost420000_tau"+tau_sig+".csv",index=None)
pd.DataFrame(np.array(cost_lost2)).to_csv(target_folder+"raf_"+roll+"_eva_lost_cost420000_tau"+tau_sig+".csv",index=None)

#nsga3_c
with open(road+"/data_example/raf_"+roll+"/nsga3_raf_"+roll+"_c_tau"+tau_sig+".json", "r", encoding="utf-8") as file:
    weight_all = json.load(file)


def pset_fore(i, weight_all, tau=tau0):
    numi = weight_all['num'][i]
    weight_i = weight_all['weight_lis'][i]

    drpsj = []
    costj = []
    investmentj = []
    lostsalej = []
    for j in range(len(weight_all['weight_lis'][i])):
        dis_j = comb_density(numi, weight_all['weight_lis'][i][j])
        drps_j = drps_one(y_eva.iloc[:, :], numi, dis_j)
        drpsj.append(drps_j)
        cost_j, investment_j, lost_sale_j = stock_cost(y_eva.iloc[:, :], numi, tau, dis_j)

        investment_j = list(map(float, investment_j))
        lost_sale_j = list(map(float, lost_sale_j))

        investmentj.append(investment_j)
        lostsalej.append(lost_sale_j)

        costj.append(cost_j)
        # print(type(investment_j))
    return drpsj, costj, investmentj, lostsalej

drps_lis = []
cost_lis = []
investment_lis = []
lostsale_lis=[]
for i in range(y_eva.shape[0]):
    resulti=pset_fore(i,weight_all)
    drps_lis.append(resulti[0])
    cost_lis.append(resulti[1])
    investment_lis.append(resulti[2])
    lostsale_lis.append(resulti[3])
res_dict = {'drps': drps_lis, 'cost': cost_lis, 'investment': investment_lis,'lostsale':lostsale_lis}
with open(target_folder+"raf_"+roll+"_eva_result_nsga3c_tau"+tau_sig+".json", "w", encoding="utf-8") as file:
        json.dump(res_dict, file)

#ideal-point result for nsga3-c
with open(target_folder+"raf_"+roll+"_eva_result_nsga3c_tau"+tau_sig+".json", "r", encoding="utf-8") as file:
    pset_res_all = json.load(file)

zv_s_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_zv_tau"+tau_sig+".csv")
wss_s_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_wss_tau"+tau_sig+".csv")
pois_s_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_pois_tau"+tau_sig+".csv")
nb_s_drps=pd.read_csv(target_folder+"raf_"+roll+"_eva_drps_nb_tau"+tau_sig+".csv")
zv_s_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_zv_tau"+tau_sig+".csv")
wss_s_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_wss_tau"+tau_sig+".csv")
pois_s_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_pois_tau"+tau_sig+".csv")
nb_s_cost=pd.read_csv(target_folder+"raf_"+roll+"_eva_cost_nb_tau"+tau_sig+".csv")
zv_s_invest=pd.read_csv(target_folder+"raf_"+roll+"_eva_invest_zv_tau"+tau_sig+".csv")
wss_s_invest=pd.read_csv(target_folder+"raf_"+roll+"_eva_invest_wss_tau"+tau_sig+".csv")
pois_s_invest=pd.read_csv(target_folder+"raf_"+roll+"_eva_invest_pois_tau"+tau_sig+".csv")
nb_s_invest=pd.read_csv(target_folder+"raf_"+roll+"_eva_invest_nb_tau"+tau_sig+".csv")
zv_s_lost=pd.read_csv(target_folder+"raf_"+roll+"_eva_lost_pois_tau"+tau_sig+".csv")
wss_s_lost=pd.read_csv(target_folder+"raf_"+roll+"_eva_lost_pois_tau"+tau_sig+".csv")
pois_s_lost=pd.read_csv(target_folder+"raf_"+roll+"_eva_lost_pois_tau"+tau_sig+".csv")
nb_s_lost=pd.read_csv(target_folder+"raf_"+roll+"_eva_lost_nb_tau"+tau_sig+".csv")

ideal_res=[]
for i in range(0,y_eva.shape[0]):
    nsga_drps_obj=np.mean(np.array(pset_res_all['drps'][i])[:,0:3],axis=1)
    nsga_cost_obj=np.mean(np.array(pset_res_all['cost'][i])[:,0:3],axis=1)
    obj_i=np.vstack((nsga_drps_obj,nsga_cost_obj)).T.tolist()
    obj_refer=[]
    obj_refer.extend(obj_i)
    obj_refer.append([zv_s_drps.iloc[i,0:3].mean(),zv_s_cost.iloc[i,0:3].mean()])
    obj_refer.append([wss_s_drps.iloc[i,0:3].mean(),wss_s_cost.iloc[i,0:3].mean()])
    obj_refer.append([pois_s_drps.iloc[i,0:3].mean(),pois_s_cost.iloc[i,0:3].mean()])
    obj_refer.append([nb_s_drps.iloc[i,0:3].mean(),nb_s_cost.iloc[i,0:3].mean()])
    obj_min=np.min(np.array(obj_refer),axis=0)
    obj_max=np.max(np.array(obj_refer),axis=0)
    obj_i=(obj_i-obj_min)/(obj_max-obj_min+(obj_max==obj_min))
    eva_i=np.sqrt(np.sum(((obj_i-0))**2,axis=1))
    refine_i=np.argmin(eva_i)
    drps_i=np.mean(np.array(pset_res_all['drps'][i])[refine_i,3:6])
    cost_i=np.mean(np.array(pset_res_all['cost'][i])[refine_i,3:6])
    invest_i=np.mean(np.array(pset_res_all['investment'][i])[refine_i,3:6])
    lost_i=np.mean(np.array(pset_res_all['lostsale'][i])[refine_i,3:6])
    ideal_res.append([drps_i,cost_i,invest_i,lost_i])

pd.DataFrame(np.array(ideal_res)).to_csv(target_folder+"raf_"+roll+"_eva_result_nsga3c_ideal_tau"+tau_sig+".csv",index=None)


#nsga3_hs
with open(road+"/data_example/raf_"+roll+"/nsga3_raf_"+roll+"_hs_tau"+tau_sig+".json", "r", encoding="utf-8") as file:
    weight_all_hs = json.load(file)
drps_lis = []
cost_lis = []
investment_lis = []
lostsale_lis=[]
for i in range(y_eva.shape[0]):
    resulti=pset_fore(i,weight_all_hs)
    drps_lis.append(resulti[0])
    cost_lis.append(resulti[1])
    investment_lis.append(resulti[2])
    lostsale_lis.append(resulti[3])
res_dict = {'drps': drps_lis, 'cost': cost_lis, 'investment': investment_lis,'lostsale':lostsale_lis}
with open(target_folder+"raf_"+roll+"_eva_result_nsga3hs_tau"+tau_sig+".json", "w", encoding="utf-8") as file:

        json.dump(res_dict, file)

#ideal-point result for nsga3-hs
with open(target_folder+"raf_"+roll+"_eva_result_nsga3hs_tau"+tau_sig+".json", "r", encoding="utf-8") as file:
    pset_res_all = json.load(file)


ideal_res=[]
for i in range(0,y_eva.shape[0]):
    nsga_drps_obj=np.mean(np.array(pset_res_all['drps'][i])[:,0:3],axis=1)
    nsga_invest_obj=np.mean(np.array(pset_res_all['investment'][i])[:,0:3],axis=1)
    nsga_lost_obj=np.mean(np.array(pset_res_all['lostsale'][i])[:,0:3],axis=1)
    obj_i=np.vstack((nsga_drps_obj,nsga_invest_obj,nsga_lost_obj)).T.tolist()
    obj_refer=[]
    obj_refer.extend(obj_i)
    obj_refer.append([zv_s_drps.iloc[i,0:3].mean(),zv_s_invest.iloc[i,0:3].mean(),zv_s_lost.iloc[i,0:3].mean()])
    obj_refer.append([wss_s_drps.iloc[i,0:3].mean(),wss_s_invest.iloc[i,0:3].mean(),wss_s_lost.iloc[i,0:3].mean()])
    obj_refer.append([pois_s_drps.iloc[i,0:3].mean(),pois_s_invest.iloc[i,0:3].mean(),pois_s_lost.iloc[i,0:3].mean()])
    obj_refer.append([nb_s_drps.iloc[i,0:3].mean(),nb_s_invest.iloc[i,0:3].mean(),nb_s_lost.iloc[i,0:3].mean()])
    obj_min=np.min(np.array(obj_refer),axis=0)
    obj_max=np.max(np.array(obj_refer),axis=0)
    obj_i=(obj_i-obj_min)/(obj_max-obj_min+(obj_max==obj_min))
    eva_i=np.sqrt(np.sum(((obj_i-0))**2,axis=1))
    refine_i=np.argmin(eva_i)
    drps_i=np.mean(np.array(pset_res_all['drps'][i])[refine_i,3:6])
    cost_i=np.mean(np.array(pset_res_all['cost'][i])[refine_i,3:6])
    invest_i=np.mean(np.array(pset_res_all['investment'][i])[refine_i,3:6])
    lost_i=np.mean(np.array(pset_res_all['lostsale'][i])[refine_i,3:6])
    ideal_res.append([drps_i,cost_i,invest_i,lost_i])

pd.DataFrame(np.array(ideal_res)).to_csv(target_folder+"raf_"+roll+"_eva_result_nsga3hs_ideal_tau"+tau_sig+".csv",index=None)


