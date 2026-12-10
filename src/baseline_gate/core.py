"""Pre-declared pass/fail reproduction of a flown mission from public SPICE kernels.
A spec (JSON) lists kernels, the spacecraft id, a search window and checks with expected value and tolerance
written BEFORE the run. The gate passes only if at least one check ran and none failed. UNTESTED items are listed and never counted as passes; a spec with no testable check fails."""
import json, hashlib, numpy as np, spiceypy as sp

RADII = {"399": 6378.137, "301": 1737.4}
MU = {"399": 398600.4418}

def _md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def _track(sc, body, t0, t1, step=60.0):
    ts = np.arange(t0, t1, step)
    s = np.array([sp.spkezr(str(sc), t, "J2000", "NONE", body)[0] for t in ts])
    return ts, s, np.linalg.norm(s[:, :3], axis=1)

def _measure(chk, sc, t0, t1):
    m = chk["metric"]
    if m == "ca_altitude":
        ts, s, d = _track(sc, chk["body"], t0, t1); i = d.argmin()
        return d[i] - chk.get("radius", RADII[chk["body"]]), "km", ts[i]
    if m == "ca_gap_hours":
        a = _track(sc, chk["bodies"][0], t0, t1); b = _track(sc, chk["bodies"][1], t0, t1)
        return (b[0][b[2].argmin()] - a[0][a[2].argmin()]) / 3600, "h", None
    if m == "vinf_change":   # energy-based v-infinity about `body` at two UTC epochs
        mu = chk.get("mu", MU[chk["body"]]); v = []
        for ep in chk["epochs"]:
            s = sp.spkezr(str(sc), sp.str2et(ep), "J2000", "NONE", chk["body"])[0]
            v.append(np.sqrt(max(np.dot(s[3:], s[3:]) - 2 * mu / np.linalg.norm(s[:3]), 0)))
        return (v[1] - v[0]) * 1000, "m/s", None
    raise ValueError(f"unknown metric {m}")

def evaluate(measured, expected, tol):
    return abs(measured - expected) <= tol

def run_spec(spec, base="."):
    import os
    kern = [os.path.join(base, k) for k in spec["kernels"]]
    for k in kern: sp.furnsh(k)
    t0, t1 = (sp.str2et(x) for x in spec["window_utc"])
    rows = []
    for c in spec["checks"]:
        if c.get("expected") is None:
            rows.append(dict(name=c["name"], status="UNTESTED", note=c.get("note", "no model for this check"))); continue
        val, unit, _ = _measure(c, spec["spacecraft"], t0, t1)
        rows.append(dict(name=c["name"], measured=round(float(val), 2), expected=c["expected"], tol=c["tol"], unit=unit,
                         status="PASS" if evaluate(val, c["expected"], c["tol"]) else "FAIL", source=c.get("source", "")))
    ran = [r for r in rows if r["status"] != "UNTESTED"]
    for k in kern: sp.unload(k)
    return dict(mission=spec["mission"], kernels={os.path.basename(k): _md5(k) for k in kern}, checks=rows,
                passed=bool(ran) and all(r["status"] == "PASS" for r in ran),
                untested=[r["name"] for r in rows if r["status"] == "UNTESTED"])
