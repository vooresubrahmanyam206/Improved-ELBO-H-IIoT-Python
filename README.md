# Improved ELBO-H for Energy-Efficient IIoT Edge Systems

This repository contains Python scripts and numerical datasets used to reproduce the comparative result figures associated with the manuscript:

**A Hybrid Optimized Lightweight Authentication Framework for Energy-Efficient Industrial Internet of Things (IIoT) Edge Systems**

## Repository contents

- `src/main.py` — runs all result-generation scripts
- `src/energy_consumption.py` — energy-consumption comparison
- `src/network_longevity.py` — alive-nodes/network-lifetime comparison
- `src/dead_nodes.py` — dead-nodes comparison
- `src/throughput.py` — throughput comparison
- `data/` — CSV files containing the numerical values reported in the manuscript
- `results/` — generated high-resolution figures

## Requirements

- Python 3.10 or later
- Matplotlib
- Pandas

Install the dependencies with:

```bash
pip install -r requirements.txt
```

## How to run

From the repository root, run:

```bash
python src/main.py
```

The generated figures will be saved in the `results` folder.

## Corrections incorporated

- The network-longevity script now uses the values from the network-longevity table.
- The dead-nodes script now uses the values from the dead-nodes table.
- The unrelated GRBFNN, CSEDA and ICSEDA code was removed.
- IB-SEC final throughput is set to `8.2 × 10⁵`, matching the table.
- The algorithm name is standardized as `G-BHO`.

## Reproducibility note

These scripts reproduce the figures from the numerical values supplied in the manuscript tables. They should not be described as the complete implementation of the Improved ELBO-H algorithm unless the underlying algorithm and simulation source code are also included.

## License

MIT License.

## Citation

If you use this repository in your research, please cite the associated Software Impacts publication.

Citation metadata is also available in `CITATION.cff`.
