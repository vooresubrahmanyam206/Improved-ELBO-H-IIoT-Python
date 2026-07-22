from pathlib import Path

from plot_utils import plot_comparison


def generate_network_longevity_plot(repo_root: Path) -> None:
    plot_comparison(
        repo_root / "data" / "network_longevity.csv",
        repo_root / "results" / "Network_Lifetime_Comparison.png",
        "Network Lifetime Comparison",
        "Number of Alive Nodes",
    )
