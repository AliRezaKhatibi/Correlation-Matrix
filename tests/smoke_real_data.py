"""Run from the repository root: python tests/smoke_real_data.py."""
from pathlib import Path
import json
import os
os.environ["MPLBACKEND"] = "Agg"
import numpy as np
root = Path(__file__).resolve().parents[1]
os.chdir(root)
nb = json.loads((root / "Corr_matrix_on_real_data.ipynb").read_text(encoding="utf-8"))
scope = {}
for i, cell in enumerate(nb["cells"]):
    if cell["cell_type"] == "code":
        exec(compile("".join(cell["source"]), f"cell-{i}", "exec"), scope)
assert scope["data"].shape == (100, 8)
d = scope["data"]
corr = scope["compute_correlation_matrix"]
assert np.isclose(np.linalg.det(corr(d["Height (m)"], d["Height (cm)"], d["Height (mm)"])), 0, atol=1e-8)
assert round(np.linalg.det(corr(d["Height (cm)"], d["Weight (kg)"], d["Age"])), 4) == 0.9659
print("Real-data notebook smoke test passed")
