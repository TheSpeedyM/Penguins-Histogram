import csv

import matplotlib.pyplot as plt
import numpy as np


features = {
    "Culmen Length (mm)": {
        "range": (30, 60),
        "width": 2,
        "color": "#e76f51",
    },
    "Culmen Depth (mm)": {
        "range": (12, 22),
        "width": 1,
        "color": "#2a9d8f",
    },
    "Flipper Length (mm)": {
        "range": (170, 235),
        "width": 5,
        "color": "#457b9d",
    },
    "Body Mass (g)": {
        "range": (2500, 6500),
        "width": 250,
        "color": "#e9c46a",
    },
}


with open("Penguins.csv", newline="", encoding="utf-8") as csv_file:
    penguins = list(csv.DictReader(csv_file))


fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Penguin Measurements", fontsize=16)

for axis, (feature, settings) in zip(axes.flat, features.items()):
    values = [
        float(row[feature])
        for row in penguins
        if row[feature].strip()
    ]
    start, end = settings["range"]
    bins = np.arange(start, end + settings["width"], settings["width"])

    axis.hist(values, bins=bins, color=settings["color"], edgecolor="white")
    axis.set_title(feature)
    axis.set_xlabel(feature)
    axis.set_ylabel("Number of penguins")
    axis.set_xlim(start, end)

plt.tight_layout()
plt.show()