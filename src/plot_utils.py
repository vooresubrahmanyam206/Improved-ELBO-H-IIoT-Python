from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


SERIES = [
    ("CPSO", "o", "--"),
    ("DEEC_KSA", "s", "-."),
    ("G_BHO", "^", ":"),
    ("IB_SEC", "D", "-"),
    ("ELBO_H", "v", "--"),
    ("Improved_ELBO_H", "*", "-"),
]

DISPLAY_NAMES = {
    "CPSO": "CPSO",
    "DEEC_KSA": "DEEC-KSA",
    "G_BHO": "G-BHO",
    "IB_SEC": "IB-SEC",
    "ELBO_H": "ELBO-H",
    "Improved_ELBO_H": "Improved ELBO-H (Proposed)",
}


def plot_comparison(
    csv_path: Path,
    output_path: Path,
    title: str,
    ylabel: str,
) -> None:
    df = pd.read_csv(csv_path)

    plt.figure(figsize=(9, 6))
    for column, marker, linestyle in SERIES:
        proposed = column == "Improved_ELBO_H"
        plt.plot(
            df["Rounds_x1e4"],
            df[column],
            marker=marker,
            linestyle=linestyle,
            linewidth=2.6 if proposed else 1.8,
            markersize=9 if proposed else 6,
            label=DISPLAY_NAMES[column],
        )

    plt.xlabel("Number of Rounds (×10⁴)")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.grid(True, linestyle="--", linewidth=0.6)
    plt.legend(loc="best")
    plt.tight_layout()
    plt.savefig(output_path, dpi=600, bbox_inches="tight")
    plt.close()
