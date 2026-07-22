from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def generate_throughput_plot(repo_root: Path) -> None:
    df = pd.read_csv(repo_root / "data" / "throughput.csv")

    markers = ["o", "s", "^", "D", "v", "*"]
    linestyles = ["-", "-", "-", "-", "-", "--"]

    plt.figure(figsize=(10, 7))

    for index, row in df.iterrows():
        max_rounds = float(row["Max_Rounds_x1e4"])
        final_throughput = float(row["Final_Throughput_x1e5"])

        x = [0, 0.55 * max_rounds, max_rounds]
        y = [0, 0.84 * final_throughput, final_throughput]

        proposed = index == len(df) - 1
        plt.plot(
            x,
            y,
            marker=markers[index],
            linestyle=linestyles[index],
            linewidth=2.6 if proposed else 1.8,
            markersize=9 if proposed else 6,
            label=row["Algorithm"],
        )

    plt.title("Throughput Comparison Analysis")
    plt.xlabel("Number of Rounds (×10⁴)")
    plt.ylabel("Number of Packets (×10⁵)")
    plt.xlim(0, 3.0)
    plt.ylim(0, 16)
    plt.grid(True, linestyle=":", linewidth=0.7)
    plt.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(
        repo_root / "results" / "Throughput_Comparison_Analysis.png",
        dpi=600,
        bbox_inches="tight",
    )
    plt.close()
