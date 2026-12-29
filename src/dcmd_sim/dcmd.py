"""Iterative DCMD interface temperature, flux, TPC, and LEP calculator."""
from __future__ import annotations

import numpy as np


def p_sat_water_pa(t_c: float) -> float:
    return float(133.322 * 10.0 ** (8.07131 - 1730.63 / (233.426 + t_c)))


def solve_dcmd(t_feed_c: float = 70.0, t_perm_c: float = 25.0, salinity_wt_pct: float = 10.0, cm: float = 2.0e-7, hf: float = 2500.0, hp: float = 2500.0, h_m: float = 420.0) -> dict[str, float]:
    a_w = max(0.7, 1.0 - 0.0052 * salinity_wt_pct)
    dh_vap = 2.35e6
    tfm, tpm = t_feed_c - 3.0, t_perm_c + 3.0
    for _ in range(40):
        j = max(cm * (a_w * p_sat_water_pa(tfm) - p_sat_water_pa(tpm)), 0.0)
        q_tot = j * dh_vap + h_m * (tfm - tpm)
        tfm = t_feed_c - q_tot / hf
        tpm = t_perm_c + q_tot / hp
    tpc = (tfm - tpm) / max(t_feed_c - t_perm_c, 1e-6)
    lep_kpa = (-2.0 * 0.6 * 0.068 * np.cos(np.deg2rad(125.0)) / 0.22e-6) / 1000.0
    return {"flux_LMH": float(j * 3600.0), "TPC": float(tpc), "T_fm_C": float(tfm), "T_pm_C": float(tpm), "LEP_kPa": float(lep_kpa)}
