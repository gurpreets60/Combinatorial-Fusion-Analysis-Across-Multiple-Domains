"""AGR-05: wheat-kernel variety (Seeds; Lublin, Poland). 210 kernels measured on soft X-ray images, 7 inputs (area,
perimeter, compactness, kernel length and width, asymmetry, groove length); predict the variety (Kama, Rosa or Canadian,
70 each).
Measure: accuracy; macro F1 also reported. Very small: wide intervals expected.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Agriculture/AGR-05_wheat_kernel_variety_seeds/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/236/seeds.zip", "AGR-05"))
df = pd.read_csv(d / "seeds_dataset.txt", sep=r"\s+", header=None,
                 names=["area", "perimeter", "compactness", "kernel_length", "kernel_width", "asymmetry", "groove_length", "variety"])
y = df.pop("variety").to_numpy() - 1

run_project(
    "AGR-05", "Wheat-kernel variety (Seeds)", df, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    class_names=["Kama", "Rosa", "Canadian"],
    paper="Charytanowicz M., Niewczas J., Kulczycki P., Kowalski P.A., Lukasik S., Zak S. (2010). Complete gradient "
          "clustering algorithm for features analysis of X-ray images. Information Technologies in Biomedicine, Advances in "
          "Intelligent and Soft Computing 69, 15-24",
    published={"Charytanowicz et al. 2010 cluster the kernels without labels; no classification accuracy to compare": "not comparable"},
    notes=["210 rows: the test part has 42 kernels, so one kernel is 2.4 points of accuracy. Small, so 10 extra splits."])
