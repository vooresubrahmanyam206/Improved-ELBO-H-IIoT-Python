from pathlib import Path

from dead_nodes import generate_dead_nodes_plot
from energy_consumption import generate_energy_consumption_plot
from network_longevity import generate_network_longevity_plot
from throughput import generate_throughput_plot


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    results_dir = repo_root / "results"
    results_dir.mkdir(exist_ok=True)

    generate_energy_consumption_plot(repo_root)
    generate_network_longevity_plot(repo_root)
    generate_dead_nodes_plot(repo_root)
    generate_throughput_plot(repo_root)

    print(f"All figures were generated in: {results_dir}")


if __name__ == "__main__":
    main()
