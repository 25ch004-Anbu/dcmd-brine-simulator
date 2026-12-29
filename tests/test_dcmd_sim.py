from dcmd_sim.dcmd import solve_dcmd


def test_tpc_bounds_and_feed_t_effect():
    lo = solve_dcmd(50.0)
    hi = solve_dcmd(80.0)
    assert 0.1 < hi["TPC"] < 1.0
    assert hi["flux_LMH"] > lo["flux_LMH"]
    assert hi["LEP_kPa"] > 100.0
