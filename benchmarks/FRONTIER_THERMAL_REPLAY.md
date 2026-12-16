# Frontier observed-segment thermal replay (NOOS 0.2.5)

Observed heat pulses persist: a constant system sized merely to a mean or a
single quantile can leave a substantial cumulative backlog, even on this
limited data. This is **a conditional stress test, not a Frontier design audit
or proposal to install thermal storage**.

## Data and boundary

Use the pinned, externally supplied workbook in the [Frontier benchmark](README.md).
All 49,869 observed 10-minute records in 52 uninterrupted segments are replayed.
The 2,691 unknown slots are not filled, not set to zero, and not bridged.
Each segment begins with zero stored heat as an explicitly optimistic boundary
condition; an actual system could enter the segment with a heat backlog.
Use the sum of the three signed secondary-loop reconstructions, then set net
negative heat-load values to zero for this queue only (68 samples). The
observational signed balance is unchanged. A timestamp is treated as
representing its 10-minute bin, not a sensor peak within that bin.

## Method and cross-check

For input q_t MW and constant removal capacity C MW, the minimum ideal energy
still queued at the end of a slot is max(0, E_(t−1) + (q_t−C)/6) MWh.
Removal can be curtailed when no heat remains. The largest E_t corresponds to
the largest contiguous cumulative excess above C in an observed segment,
because resetting the running sum at zero discards any prior negative prefix.
A second prefix-minimum implementation checks the equality for every reported
capacity case. Small random traces were also checked by exhaustive enumeration
of all intervals. For a chosen storage ceiling, monotonicity in C supports a
bisection bracket (width at most 0.001 MW; upper endpoint feasible in replay).
Exceedance streaks count strictly q_t > C; they are not the same as a backlog
remaining positive after an exceedance.

| Constant heat removal | Largest ideal backlog | Longest continuous exceedance |
|---|---:|---:|
| Observed mean, 9.091 MW (after clipping) | 858.69 MWh | 16 h 40 min |
| Observed 95th percentile, 14.703 MW | 59.71 MWh | 3 h 50 min |
| 15 MW | 55.00 MWh | 3 h 50 min |
| 18 MW | 14.98 MWh | 2 h 10 min |
| 20 MW | 5.98 MWh | 1 h 40 min |
| 22 MW | 1.97 MWh | 1 h 10 min |

In the inverse calculation about 26.338 MW (the observed maximum) is required
with zero ideal storage, while a hypothetical 10 MWh buffer brackets the
required constant removal at 19.10576–19.10657 MW. These are constraints
for the observed bins alone. They do not include charging/discharging rates,
heat exchanger approach temperature, weather, parasitic power, reservoir heat
losses, operating outages, temperature limits or redundancy. No estimate of
real hardware size, chronological full-year reliability or human capacity is
made. Frontier is liquid-cooled, not an orbital radiator.
[Sun et al. (2024)](https://doi.org/10.1038/s41597-024-03913-w) describes the sensors and topology.

## Reproduce
```sh
python -m benchmarks.frontier_thermal_replay /path/to/pinned-frontier.xlsx --output results/frontier-thermal-replay.json
python -m unittest discover -s tests -v
```
