import argparse
import numpy as np
import pandas as pd

from pymoo.core.problem import ElementwiseProblem

from pymoo.operators.crossover.sbx import SBX
from pymoo.operators.mutation.pm import PM
from pymoo.operators.sampling.rnd import FloatRandomSampling
from pymoo.algorithms.moo.nsga3 import NSGA3

from pymoo.util.ref_dirs import get_reference_directions
from pymoo.termination import get_termination
from pymoo.optimize import minimize
import time
import json
import multiprocessing
from pymoo.config import Config

Config.warnings['not_compiled'] = False

zv_r = wss_r = poisdamp_r = nbdamp_r = y_refer = None
TAU = 0.8
HORIZON = 22

#roll1:1;roll2:2;roll3:3
def parse_args():
    p = argparse.ArgumentParser(description="NSGA-III RAF weight optimization")
    p.add_argument("--ncores", type=int, default=2)
    p.add_argument("--tau", type=float, default=0.8)
    # -140/-84 for roll1, -112/-56 for roll2, and -84/-28 for roll3
    p.add_argument("--start", type=int, default=-140)
    p.add_argument("--end", type=int, default=-84)
    p.add_argument("--start_path", type=str, default="./data_example/start_roll.csv")
    p.add_argument("--roll_num", type=int, default=1)

    p.add_argument("--zv_path", type=str,
                   default="./data_example/m5_roll1/wss_reference_dist.csv")
    p.add_argument("--wss_path", type=str,
                   default="./data_example/m5_roll1/zv_reference_dist.csv")
    p.add_argument("--pois_path", type=str,
                   default="./data_example/m5_roll1/pois_reference_dist.csv")
    p.add_argument("--nb_path", type=str,
                   default="./data_example/m5_roll1/nb_reference_dist.csv")
    p.add_argument("--data_path", type=str,
                   default="./data_example/m5_example.csv")
    p.add_argument("--out_path", type=str,
                   default="./data_example/m5_roll1/nsga3_m5_roll1_hs_tau80.json")
    return p.parse_args()


def init_worker(cfg):
    global zv_r, wss_r, poisdamp_r, nbdamp_r, y_refer, TAU, HORIZON
    TAU = cfg["tau"]
    HORIZON = cfg["horizon"]
    zv_r = pd.read_csv(cfg["zv_path"])
    wss_r = pd.read_csv(cfg["wss_path"])
    poisdamp_r = pd.read_csv(cfg["pois_path"])
    nbdamp_r = pd.read_csv(cfg["nb_path"])
    start_csv = pd.read_csv(cfg["start_path"])
    roll_num = cfg["roll_num"]
    target_rows1 = [0]
    target_rows1.extend([i for i in (np.where(start_csv.iloc[:, roll_num] > 0)[0] + 1).tolist()[0:]])
    y_refer = pd.read_csv(cfg["data_path"], skiprows=lambda x: x not in target_rows1).iloc[:, cfg["start"]:cfg["end"]]


def dist_series(model, num, time):
    dis_ser_lis = model.iloc[num, time].split()
    dis_ser = np.array(list(map(float, dis_ser_lis)))
    if model.iloc[num, time] != '1':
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
    if prob_str != '1':
        value = np.floor(dis_ser)
        p = dis_ser - value
        cdf = np.cumsum(p)
    else:
        value = np.array([0])
        p = np.array([1])
        cdf = np.array([1])
    return dis_ser, value, p, cdf


def comb_density(num, weight, horizon=None):
    comb_res = []
    # raf:3
    for t in range(horizon):
        dis_ser1, value1, p1, cdf1 = dist_series(zv_r, num, t)
        dis_ser2, value2, p2, cdf2 = dist_series(wss_r, num, t)
        dis_ser3, value3, p3, cdf3 = dist_series(poisdamp_r, num, t)
        dis_ser4, value4, p4, cdf4 = dist_series(nbdamp_r, num, t)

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
                        comb_den[j] += weight[k] * p_lis[k][np.where(value_lis[k] == support[j])[0]]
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


def drps_one(y, num, prob_lis, horizon=None):
    drps_hat = 0
    for i in range(horizon):
        drps_i = 0
        dis_ser_i, value_i, p_i, cdf_i = dist_series_one(prob_lis[i])
        for m in range(0, max(int(np.max(value_i)), y.iloc[num, i])):
            if m in value_i:
                if len(cdf_i[np.where(value_i == m)[0]]) > 1:
                    # an abnormal case
                    drps_i = 10000
                else:
                    drps_i = drps_i + (cdf_i[np.where(value_i == m)[0]] - (m >= y.iloc[num, i])) ** 2
            else:
                if m > np.max(value_i):
                    drps_i += (1 - (m >= y.iloc[num, i])) ** 2
                elif m < np.min(value_i):
                    drps_i += (0 - (m >= y.iloc[num, i])) ** 2
                else:
                    drps_i += (cdf_i[np.where(value_i <= m)[0][-1]] - (m >= y.iloc[num, i])) ** 2
        drps_i = float(drps_i)
        drps_hat += drps_i / horizon
    return drps_hat


def multi_stock(y, num, tau, prob_lis, horizon=None):
    investment_hat = 0
    lost_hat = 0
    stock = 0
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

        investment_hat += invest_i
        lost_hat += lost_i
    return investment_hat, lost_hat


class MyProblem(ElementwiseProblem):

    def __init__(self, num, tau, y):
        super().__init__(n_var=3,
                         n_obj=3,
                         n_ieq_constr=2,
                         xl=np.array([0, 0, 0]),
                         xu=np.array([1, 1, 1]))
        self.num = num
        self.tau = tau
        self.y = y

    def _evaluate(self, x, out, *args, **kwargs):
        comb = comb_density(self.num, [x[0], x[1], x[2]])

        f1 = drps_one(self.y, self.num, comb)
        f2, f3 = multi_stock(self.y, self.num, self.tau, comb)

        g1 = x[0] + x[1] + x[2] - 1
        g2 = - (x[0] + x[1] + x[2])

        out["F"] = [f1, f2, f3]
        out["G"] = [g1, g2]


def optimal_weights3(num, tau=None, y=None):
    ref_dirs = get_reference_directions("das-dennis", 3, n_partitions=6)
    algorithm = NSGA3(
        pop_size=40,
        n_offsprings=10,
        sampling=FloatRandomSampling(),
        crossover=SBX(prob=0.9, eta=15),
        mutation=PM(eta=20),
        eliminate_duplicates=True,
        ref_dirs=ref_dirs
    )
    problem = MyProblem(num, tau, y)
    termination = get_termination("n_gen", 50)
    res_w = minimize(problem,
                     algorithm,
                     termination,
                     seed=1,
                     save_history=False,
                     verbose=False)
    return [num, res_w.X.tolist(), res_w.F.tolist()]


def main():
    args = parse_args()
    cfg = {
        "tau": args.tau,
        "horizon": args.end - args.start,
        "start": args.start,
        "end": args.end,
        "zv_path": args.zv_path,
        "wss_path": args.wss_path,
        "pois_path": args.pois_path,
        "nb_path": args.nb_path,
        "data_path": args.data_path,
    }
    init_worker(cfg)

    start_time = time.time()
    with multiprocessing.Pool(processes=args.ncores, initializer=init_worker,
                              initargs=(cfg,)) as pool:
        task_ids = [i for i in range(0, y_refer.shape[0])]
        # parallel
        results = pool.map(optimal_weights3, task_ids)
        print("Done:")
    num_lis = []
    weight_lis = []
    obj_lis = []
    end_time = time.time()
    print("Run time:", end_time - start_time, "s")
    for i in range(y_refer.shape[0]):
        num_lis.append(results[i][0])
        weight_lis.append(results[i][1])
        obj_lis.append(results[i][2])
    res_dict = {'num': num_lis, 'weight_lis': weight_lis, 'obj_lis': obj_lis}
    with open(args.out_path, "w", encoding="utf-8") as file:

        json.dump(res_dict, file)


if __name__ == "__main__":
    main()
