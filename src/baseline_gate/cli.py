import argparse, json, os, sys
from .core import run_spec
def main(argv=None):
    ap = argparse.ArgumentParser(prog="baseline-gate"); ap.add_argument("spec"); ap.add_argument("--kernel-dir", default=None)
    ap.add_argument("--receipt", default=None, help="write JSON receipt here")
    a = ap.parse_args(argv)
    spec = json.load(open(a.spec)); r = run_spec(spec, a.kernel_dir or os.path.dirname(os.path.abspath(a.spec)))
    for c in r["checks"]:
        print(f'{c["status"]:9s} {c["name"]}', "" if c["status"] == "UNTESTED" else f'measured {c["measured"]} {c["unit"]} vs {c["expected"]} +/- {c["tol"]}')
    print("GATE:", "PASS" if r["passed"] else "FAIL", "| untested:", r["untested"] or "none")
    if a.receipt: json.dump(r, open(a.receipt, "w"), indent=2)
    sys.exit(0 if r["passed"] else 1)
