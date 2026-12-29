# `G-05` — Membrane Distillation (DCMD) Heat-Mass Transfer & Wetting Threshold Simulator

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Separations & Membranes | **Tier:** Advanced | **Priority Score:** 8.38/10 (Rank #20)  
> **Contribution Class:** `Standard Implementation + Wetting Audit` | **Data Provenance:** `deterministic_heat_mass_transfer`

## Engineering Problem
Direct Contact Membrane Distillation (DCMD) treats hypersaline ZLD brines (100,000–250,000 mg/L TDS) where RO hits osmotic limits, yet suffers **temperature polarization** (reducing flux 40–60%) and pore wetting risk.

## Scope & Implementation Summary
Direct Contact Membrane Distillation (DCMD) coupled heat-mass transfer simulator solving Temperature Polarization Coefficient (TPC), Knudsen-molecular permeate flux, and Liquid Entry Pressure (LEP) wetting margin.

## Mathematical Model & Governing Equations
- Flux: $J = C_m (P_v(T_{f,m}) - P_v(T_{p,m}))$
- TPC: $\mathrm{TPC} = \frac{T_{f,m} - T_{p,m}}{T_{f,b} - T_{p,b}}$, LEP (Laplace): $\mathrm{LEP} = \frac{-2 B \gamma_L \cos\theta}{r_{max}}$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/dcmd-brine-simulator.git
cd dcmd-brine-simulator
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m dcmd_sim.cli --out-dir results
```

## Repository Layout
```text
dcmd-brine-simulator/
├── src/dcmd_sim/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Lawson, K. W., & Lloyd, D. R. (1997). Membrane distillation. *J. Membr. Sci.*, 124(1), 1-25.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/dcmd-brine-simulator`.
