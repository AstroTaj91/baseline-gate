# Pre-registration: GMAT reproduction of the Juice lunar-Earth flyby (10 Dec 2026)

Written BEFORE any propagation, GMAT script or comparison was run. Commit time is the timestamp.
Taj Sarin, Tempus Innovation Corp. AI assistance: Claude (Anthropic). Mission 20, step 8 (independent check).

## Claim (as worded)
Starting from ESA's reconstructed Juice state (SPICE kernel juice_orbm_000059_240817_240827_v01.bsp) at 2024-08-18 12:00 UTC,
GMAT R2026a with a documented force model reproduces, against the same kernel:
1. Moon closest-approach altitude within 20 km and time within 60 s;
2. Earth closest-approach altitude within 50 km and time within 60 s;
3. the state at 2024-08-22 21:55:00 UTC within 1000 km in position and 2 m/s in velocity.

## Why these numbers
Tolerances are set from the size of the effects left out (solar radiation pressure, small thrusting, kernel fit error), not from any run.
For scale only: a Padua student thesis (Ronconi 2024) started a simplified GMAT run and ended about 5,700 km off at the same epoch,
which suggests check 3 is the hard one.

## Force model (fixed now)
Point masses Sun, Mercury to Neptune barycentres, Earth (JGM-2 or better, as in GMAT defaults), Moon (LP165P), DE-series ephemeris as GMAT ships it.
No SRP, no thrust. If the kernel segment shows a thrust or desaturation in the window, that fact is reported, not tuned away.

## Outcome classes
- HELD: all three checks pass. Label T3, wording "reproduced in NASA's open source GMAT".
- PARTIAL: checks 1 and 2 pass, check 3 fails. Report the miss and the size of each left-out effect.
- KILLED: check 1 or 2 fails.
- NOT RUN: GMAT not executed. The claim stays untested; no GMAT wording anywhere. A Python propagator result is labelled T2 only.

## p_hold (written before reading any result)
p_hold = 0.50. Basis: flyby geometry is well modelled by point masses, but the Earth pass at 6,839 km amplifies small errors over 4 days,
and the one public attempt missed badly. Largest risk is check 3.

## Not claimed
First LEGA, first GMAT model of Juice, or any new science. Prior work: Dietz et al. (ESA), Ronconi thesis (Padova 2024), Basso IAC-24.
