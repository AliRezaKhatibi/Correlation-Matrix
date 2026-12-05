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
