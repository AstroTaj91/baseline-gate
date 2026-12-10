---
title: "baseline-gate: pre-declared pass/fail reproduction of flown trajectories from public kernels"
author: Taj Sarin (Tempus Innovation Corp.)
status: DRAFT, not submitted
---
## Summary
A small tool that turns "we reproduced a flown mission" into a checkable receipt: tolerances are fixed in a spec before the run, results are measured from public SPICE kernels, untestable items are listed as UNTESTED, and kernel md5s are recorded.
## Statement of need
Reproduction claims in trajectory work are often informal. A fixed spec plus exit code makes a baseline gate repeatable in CI. Related work: the Tudat validation paper (arXiv 2510.23179) compares propagators with SPICE and Horizons for orbiters but no pre-declared tolerance spec was found there, and NASA NESC has a trajectory reverse-engineering effort that we did not open. We found no packaged equivalent in a web-only pass (10 Dec 2026), which is weak evidence of novelty, not proof; no code search was done. Related practice: LuPNT cross-validates against Orekit and GMAT with tolerances set a factor of about 2 to 20 above the measured difference, i.e. calibrated after the fact; baseline-gate instead fixes tolerances before the run. Both approaches are legitimate; ours is stricter about hindsight.
## Validation
Juice lunar-Earth flyby (ESA reconstructed orbit file, DE432s): four checks pass; one is UNTESTED. This is a consistency check of ESA's kernel against ESA's numbers, not an independent reproduction. A test confirms the gate fails when a tolerance is tightened below the measured offset.
## Limits
Three metrics; Earth/Moon radii fixed; two-body v-infinity; not a substitute for GMAT or independent tools.
## AI disclosure
Built with Claude (Anthropic) under the author's direction.
