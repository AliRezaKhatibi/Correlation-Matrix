# Correlation-Matrix
Analysis of the Determinant of the Correlation Matrix


## Reproduce the real-data notebook
Run from the repository root with Python 3.10+:
```sh
python -m pip install pandas numpy seaborn matplotlib jupyter
python tests/smoke_real_data.py
jupyter notebook Corr_matrix_on_real_data.ipynb
```
The dataset is tracked at `Data/height_weight_bmi_with_age.csv`. The smoke test executes the notebook code cells and checks the original determinants. No file relocation is needed.

## Notebook examples

- [Real-data notebook](Corr_matrix_on_real_data.ipynb): compares height expressed in metres, centimetres and millimetres with a separate height/weight/age calculation.
- [Original correlation matrix notebook](Correlation%20Matrix.ipynb): earlier experiment.

Converting a nonconstant height variable between positive unit scales does not create independent information. Its three standardized copies coincide (up to rounding), so their ideal correlation matrix has rank one, with two zero eigenvalues and determinant zero. A tiny nonzero computed determinant is not evidence that these measurements contain distinct variables.

## Interpreting the determinant

A valid correlation matrix is symmetric positive semidefinite with unit diagonal. Its determinant lies between zero and one in exact arithmetic: zero indicates linear dependence among standardized variables, while one is attained for the identity matrix. Very small determinants can also arise from many correlated variables, so compare matrices with the same dimension and inspect their eigenvalues. In floating-point computations, use `numpy.linalg.slogdet` for a stable log-determinant and treat near-zero values using a scale-aware tolerance. Constant columns have undefined Pearson correlations and should be handled explicitly before computing the determinant.

## Runnable example

With NumPy installed, run [`examples/equicorrelation.py`](examples/equicorrelation.py) from the repository root:

```bash
python examples/equicorrelation.py
```
