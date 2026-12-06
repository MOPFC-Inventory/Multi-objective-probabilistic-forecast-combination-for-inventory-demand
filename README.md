# README

This repository contains code and example data for intermittent-demand forecasting, forecast combination, and evaluation. It supports the M5 and RAF datasets and multiple rolling-origin settings (`roll1`, `roll2`, `roll3`) and cost settings (`tau80`, `tau90`, `tau95`).

## Dependencies

### R

- `maxLik`

### Python

- `numpy`
- `pandas`
- `scipy`
- `pymoo`

Example installation:

```bash
pip install numpy pandas scipy pymoo
```

```R
install.packages("maxLik")
```

## Data

Under `data_example/`, the example files are:

- `m5_example.csv`
- `raf_example.csv`

Replace these with the corresponding real data and keep the same format.

Data sources:

- M5 dataset: https://github.com/Mcompetitions/M5-methods
- RAF dataset: available from the R package `fable.intermittent`

## Directory Layout

Create roll-specific folders for each dataset and roll setting:

```text
data_example/
├── m5_example.csv
├── raf_example.csv
├── m5_roll1/
│   ├── tau80_metric/
│   ├── tau90_metric/
│   └── tau95_metric/
├── m5_roll2/
│   ├── tau80_metric/
│   ├── tau90_metric/
│   └── tau95_metric/
├── m5_roll3/
│   ├── tau80_metric/
│   ├── tau90_metric/
│   └── tau95_metric/
├── raf_roll1/
│   ├── tau80_metric/
│   ├── tau90_metric/
│   └── tau95_metric/
├── raf_roll2/
│   ├── tau80_metric/
│   ├── tau90_metric/
│   └── tau95_metric/
└── raf_roll3/
    ├── tau80_metric/
    ├── tau90_metric/
    └── tau95_metric/
```

The `tau*_metric/` folders store metric results under different cost settings.

## Example Run: RAF, roll1, cost parameter `(1, 4)`

The following example uses RAF data, `roll1`, and cost parameter `(1, 4)`.

### 1. Generate individual forecasts

```bash
Rscript wss_zv_raf.R 4 1 44 "./data_example/raf_roll1/" 1 66
Rscript pois_raf.R 4 1 72 "./data_example/raf_roll1/"
Rscript nb_raf.R 4 1 72 "./data_example/raf_roll1/"
```

### 2. Generate forecast combinations excluding Simple Average

```bash
Rscript drpsopt_raf.R 4 "./data_example/raf_roll1/" "drps_weight_raf_roll1.csv" 45 66
```

```bash
Rscript cost_opt_raf.R 4 "./data_example/raf_roll1/" "cost_80_weight_raf_roll1_seed42.csv" 45 66 1 4 42
```

```bash
Rscript weighted_opt_raf.R 4 "./data_example/raf_roll1/" "weighted_drps25_80_weight_raf_roll1_seed42.csv" 45 66 1 4 42 0.25
```

```bash
Rscript weighted_opt_raf.R 4 "./data_example/raf_roll1/" "weighted_drps50_80_weight_raf_roll1_seed42.csv" 45 66 1 4 42 0.5
```

```bash
Rscript weighted_opt_raf.R 4 "./data_example/raf_roll1/" "weighted_drps75_80_weight_raf_roll1_seed42.csv" 45 66 1 4 42 0.75
```

### 3. Run NSGA-III based combination methods

NSGA-III with cost objective (`NSGA-III-c`):

```bash
python nsga3c_raf.py \
  --ncores 4 \
  --tau 0.8 \
  --start 44 --end 66 \
  --zv_path ./data_example/raf_roll1/zv_reference_dist.csv \
  --wss_path ./data_example/raf_roll1/wss_reference_dist.csv \
  --pois_path ./data_example/raf_roll1/pois_reference_dist.csv \
  --nb_path ./data_example/raf_roll1/nb_reference_dist.csv \
  --data_path ./data_example/raf_example.csv \
  --out_path ./data_example/raf_roll1/nsga3_raf_roll1_c_tau80.json
```

NSGA-III with holding/shortage objectives (`NSGA-III-hs`):

```bash
python nsga3hs_raf.py \
  --ncores 4 \
  --tau 0.8 \
  --start 44 --end 66 \
  --zv_path ./data_example/raf_roll1/zv_reference_dist.csv \
  --wss_path ./data_example/raf_roll1/wss_reference_dist.csv \
  --pois_path ./data_example/raf_roll1/pois_reference_dist.csv \
  --nb_path ./data_example/raf_roll1/nb_reference_dist.csv \
  --data_path ./data_example/raf_example.csv \
  --out_path ./data_example/raf_roll1/nsga3_raf_roll1_hs_tau80.json
```

## Evaluation

### Produce metric results for every method on each series

```bash
python evaluation_raf.py \
  --roll "roll1" \
  --tau0 0.8 \
  --tau_sig "80" \
  --start 66 --end 72
```

### Pareto-set comparison and trade-off analysis

Compare the Pareto set with other methods, compare the DRPS-opt and Cost-opt trade-off results, and report the proportions of Dominating / Dominated / Trade-off:

```bash
python evaluation_raf.py \
  --roll "roll1" \
  --tau_sig "80"
```

### Results of different point-selection methods for NSGA-III

```bash
python evaluation_raf.py \
  --roll "roll1" \
  --tau_sig "80"
```

### NSGA-III-c Pareto-set improvement over other methods

Calculate the mean, median, statistical tests, and confidence intervals of the performance improvement of the NSGA-III-c Pareto set over other methods:

```bash
python evaluation_raf.py \
  --tau_sig "80" \
  --nsga_obj "c"
```

### NSGA-III-c after ideal-method selection

Calculate the mean, median, statistical tests, and confidence intervals of the performance improvement after selecting a solution from NSGA-III-c using the ideal method:

```bash
python evaluation_raf.py \
  --tau_sig "80" \
  --nsga_obj "c"
```

## M5 Data

The workflow for M5 is broadly similar, but the data included in each roll must first be determined:

```bash
python m5_start.py
```

After that, use the `roll_num` parameter to control which roll is used:

- R programs: `roll_num` is `2`, `3`, or `4`.
- Python programs: `roll_num` is `1`, `2`, or `3`.

## Cost Robustness Check

```bash
python evaluation_raf.py \
  --roll "roll1" \
  --tau_sig "80" \
  --c2_ori 4
```
