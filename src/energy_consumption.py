from pathlib import Path

from plot_utils import plot_comparison


def generate_energy_consumption_plot(repo_root: Path) -> None:
    plot_comparison(
        repo_root / "data" / "energy_consumption.csv",
        repo_root / "results" / "Energy_Consumption_Comparison.png",
        "Energy Consumption Comparison",
        "Energy Consumption (J)",
    )
