from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from dcmd_sim.dcmd import solve_dcmd


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    tfs = np.linspace(45, 85, 17)
    runs = [solve_dcmd(t_feed_c=float(t)) for t in tfs]
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.2), dpi=180)
    axes[0].plot(tfs, [r["flux_LMH"] for r in runs], "o-", lw=2, color="#2563eb")
    axes[0].set(xlabel="Feed Bulk T (°C)", ylabel="Permeate Flux (LMH)", title="DCMD Flux vs Feed Temperature")
    axes[0].grid(alpha=0.25)
    axes[1].plot(tfs, [r["TPC"] for r in runs], "s-", lw=2, color="#0f766e")
    axes[1].set(xlabel="Feed Bulk T (°C)", ylabel="TPC", title="Temperature Polarization Coefficient")
    axes[1].grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    d70 = solve_dcmd(70.0)
    (out_dir / "summary.json").write_text(json.dumps({"project_id": "G-05", "data_origin": "deterministic_heat_mass_transfer", "at_70C": d70}, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# G-05 Verification Report\n\n- **@ 70°C / 10 wt% brine:** Flux={d70['flux_LMH']:.2f} LMH, TPC={d70['TPC']:.3f}, LEP={d70['LEP_kPa']:.1f} kPa\n", encoding="utf-8")


if __name__ == "__main__":
    main()
