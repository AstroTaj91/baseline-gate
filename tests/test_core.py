import os, json, pytest
from baseline_gate import run_spec, evaluate
def test_evaluate_edges():
    assert evaluate(330, 300, 30) and not evaluate(330.1, 300, 30)
K = os.environ.get("BG_KERNELS", "/home/claude/work/lega")
need = all(os.path.exists(f"{K}/{f}") for f in ["naif0012.tls", "de432s.bsp", "juice_orbm_000059_240817_240827_v01.bsp"])
@pytest.mark.skipif(not need, reason="kernels not present")
def test_juice_gate_passes_and_reports_untested():
    spec = json.load(open(os.path.join(os.path.dirname(__file__), "..", "examples", "juice_lega.json")))
    r = run_spec(spec, K)
    assert r["passed"] and r["untested"] == ["Deterministic saving about 150 m/s"]
@pytest.mark.skipif(not need, reason="kernels not present")
def test_gate_fails_when_tolerance_is_tightened():
    spec = json.load(open(os.path.join(os.path.dirname(__file__), "..", "examples", "juice_lega.json")))
    spec["checks"][0]["tol"] = 0.5   # measured 754.7 vs 752
    assert not run_spec(spec, K)["passed"]

def test_all_untested_does_not_pass():
    spec = {"mission": "x", "kernels": [], "spacecraft": "-1", "window_utc": ["2024-01-01T00:00:00", "2024-01-02T00:00:00"],
            "checks": [{"name": "n", "expected": None}]}
    import spiceypy as sp
    sp.furnsh(os.path.join(K, "naif0012.tls")) if os.path.exists(K + "/naif0012.tls") else None
    r = run_spec(spec, K)
    assert r["passed"] is False and r["untested"] == ["n"]
