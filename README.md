# baseline-gate
Write the pass marks first, then let public kernels decide. A JSON spec lists kernels, a spacecraft, a window and checks with expected value and tolerance; the tool measures from the kernels, prints PASS/FAIL, lists anything it could not test, writes a receipt with kernel md5s and exits non-zero on failure. Draft v0.1.0.
```
pip install -e .
baseline-gate examples/juice_lega.json --kernel-dir /path/to/kernels --receipt receipt.json
```
Example (Juice lunar-Earth flyby, 19-20 Aug 2024): Moon 754.7 km vs 752 +/- 100, Earth 6798.6 km vs 6839 +/- 300, gap 24.7 h vs 24 +/- 2, v-inf gain 308 m/s vs 300 +/- 30: PASS; the 150 m/s saving is reported UNTESTED, not passed. Metrics: ca_altitude, ca_gap_hours, vinf_change (two-body energy about a body; raw, so read the epochs carefully). Limits: Earth/Moon radii hard-coded (6378.137 / 1737.4 km; ESA's paper uses 6371 km for Earth, which explains part of a 40 km offset), no GMAT re-flight, tolerances are the author's. Built with Claude (Anthropic) under Taj Sarin's direction, Tempus Innovation Corp. MIT.
