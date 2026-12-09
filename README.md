# Packed-bed reactor | Digital model and selectivity optimization

Chemical engineering portfolio project based on Fogler, *Elements of Chemical Reaction Engineering*, Example 8–5. Independent implementation and extension; not plant-validated.

## Objective
Model an isothermal catalytic bed with competing formation and consumption of intermediate C, including pressure drop, and find the catalyst inventory maximizing C production.

## Model
A + 2B → C; 2A + 3C → D. R1 = 100 CA CB² is A disappearance in reaction 1; R2 = 1500 CA² CC³ is C disappearance in reaction 2. Concentrations are Ci = 0.2 (Fi/FT)y, where y=P/P0. Species balances are (-R1−2R2/3, −2R1, R1−R2, R2/3); dy/dW = −0.0019 FT/(40y). Feed: A=B=10 mol/min, C=D=0, y=1. Ideal gas, constant temperature, negligible transport resistance.

## Verified results
| Metric | 1000 kg | Maximum C |
|---|---:|---:|
| Catalyst (kg) | 1000 | 187.481 |
| C (mol/min) | 3.5141 | 4.0384 |
| D (mol/min) | 0.4385 | 0.1223 |
| P/P0 | 0.2579 | 0.8751 |
| C/D | 8.01 | 33.01 |

The model predicts 14.92% more C with 81.25% less catalyst. This is a production optimum, not an economic optimum. Absolute pressure, geometry, heat transfer and plant validation are unavailable.

## Reproduce
Python 3.10+; run `pip install -r requirements.txt`, `python model.py`, and `python analysis.py`. The analysis generates profiles.csv and three PNG plots locally.

Open the standalone [Jupyter notebook](PBR_Portfolio.ipynb) or [run in Google Colab](https://colab.research.google.com/github/foreronicolas2020-cyber/pbr-reactor-optimization/blob/main/PBR_Portfolio.ipynb).

Validation: stoichiometric extent identities, nonnegative flows and positive pressure; adaptive RK45 with tight tolerances. Selectivity is undefined at inlet. Sensitivity scenarios are hypothetical, not experimental data.
