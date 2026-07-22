from pathlib import Path

from plot_utils import plot_comparison


def generate_dead_nodes_plot(repo_root: Path) -> None:
    plot_comparison(
        repo_root / "data" / "dead_nodes.csv",
        repo_root / "results" / "Dead_Nodes_Comparison.png",
        "Number of Dead Nodes Comparison",
        "Number of Dead Nodes",
    )
