# Pre-registration amendment v2: Juice GMAT reproduction with solar radiation pressure (10 Dec 2026)

Written BEFORE the SRP GMAT script was run. Commit time is the timestamp. Amends docs/PREREG_juice_gmat.md (commit 5d2f4ef), which is unchanged.
Taj Sarin, Tempus Innovation Corp. AI assistance: Claude (Anthropic). Mission 20, step 8.

## What v1 found (for the record)
GMAT without SRP: Moon altitude -0.19 km, Earth altitude -9.5 km, final state 332.8 km and 1.687 m/s (limits 20 km, 50 km, 1000 km and 2 m/s). v1 outcome: HELD, narrowly.
A fresh Opus audit (10 Dec) found a steady unmodelled anti-Sun acceleration of about 3.7e-8 m/s^2 in the kernel (solar radiation pressure) and estimated, linearly in its own Python propagator (T2, not GMAT), that adding it would give about 430 km and 2.19 m/s, failing check 3.

## Corrections to v1 text (no result changes)
- v1 says "the Earth pass at 6,839 km". The kernel gives 6,798.5 km (continuous minimisation). 6,839 km came from an example file and is wrong.
- The second v1 script (juice_pointmass.script) is a "no lunar field" variant: Earth JGM-2 20x20 kept, Moon as a point mass only. It was not pre-registered and is reported as information, not as a test.
- v1 promised to report thrust or desaturation in the window. That check has NOT been run (see Not done).

## New claim (as worded)
With a spherical SRP term added to the v1 force model, GMAT R2026a reproduces the same ESA kernel, from the same start state, with the same three checks and the same tolerances as v1:
1. Moon closest-approach altitude within 20 km and 60 s;
2. Earth closest-approach altitude within 50 km and 60 s;
3. state at 2024-08-22 21:55:00 UTC within 1000 km and 2 m/s.

## SRP setting (fixed now, not tuned)
Cr = 1.0; SRPArea = 16.6 m^2; DryMass = 2000 kg; flux 1367 W/m^2 at 1 AU; spherical model; shadows by GMAT defaults.
This gives about 3.7e-8 m/s^2 at 1.01 AU, the value the auditor measured from the kernel's quiet arcs. Disclosure: the value comes from the same kernel being scored, from the residual in quiet arcs, not from the check-3 outcome. It is therefore a fitted term, and the claim is "reproduces with one fitted SRP parameter", not "reproduces from first principles". No other parameter is changed. No re-tuning after the run: one run, one outcome.

## Outcome classes
- HELD-v2: all three checks pass. Wording: "reproduced in NASA's open source GMAT within pre-registered tolerances, with one SRP parameter taken from the kernel's own residual".
- PARTIAL-v2: checks 1 and 2 pass, check 3 fails. Report the miss. The publishable claim narrows to flyby geometry (checks 1 and 2); the final-state agreement is reported as sensitive to SRP and lunar field.
- KILLED-v2: check 1 or 2 fails. Do not use GMAT wording for the SRP model; v1 stays as recorded.
- NOT RUN: no GMAT wording for v2.
Whatever v2 shows, v1's numbers stay in the record unchanged.

## p_hold (written before any v2 result)
p_hold = 0.30. Basis: the auditor's linear estimate puts check 3 at 2.19 m/s against the 2 m/s mark, so it more likely fails; but GMAT's shadow handling and the true SRP direction could reduce the miss, and checks 1 and 2 should stay far inside tolerance.

## Not done in this step
Thrust and desaturation check (needs ESA operations notes); DE424 against the kernel's own ephemeris; Monte Carlo over the SRP value. Not claimed: first LEGA, new science, or "verified by NASA or ESA".
