# Frontier 2023: missingness and limited interpolation

On the pinned public mirror, 2,691 of 52,560 10-minute slots are absent
(448.5 hours, 5.120%). This is 8.5 hours more than the source paper's
approximate 440 h; no different source version or explanation is assumed.
There are 51 contiguous gaps. May and June account for 2,312 absent slots
(85.92%). The longest runs from May 26 23:50 to May 29 15:40 (end exclusive,
63 h 50 min), followed by June 8–9 (27 h) and January 23–24 (23 h 10 min).
Timestamps are as recorded, not timezone-aligned against ORNL incident logs.

## Cause finding

[Sun et al., Data Records and Technical Validation](https://doi.org/10.1038/s41597-024-03913-w)
attribute missingness overall to planned maintenance and unplanned downtime
affecting Frontier and the data-acquisition system. The publication does not
link those explanations to individual intervals. Its historian sampling
description mentions 15 minutes, whereas the released recording grid is
10 minutes; public material consulted does not identify the exact export or
alignment transformation that would reconcile both descriptions. That
discrepancy is not evidence of a specific outage.

The [2023 OLCF operating report](https://www.olcf.ornl.gov/wp-content/uploads/OLCF-2023-OAR-Report-FINAL.pdf#page=42)
reports production availability with Frontier April–December, not a January–
December power/heat acquisition event log. The [October status slides](https://www.olcf.ornl.gov/wp-content/uploads/melesse-vegara_frontier-status-updates_101823.pdf#page=4)
show scheduled downtime indicators on October 18–21; there are no missing
timestamps on those dates in this workbook. A planned indicator does not
establish that an event occurred, but a compute status calendar cannot be
treated as a missing telemetry ledger. We found no public interval-by-interval
incident mapping for the May or June gaps. Instrument failure, computer
downtime, and power draws during either cannot be distinguished from a missing
row. Do not set any gap to zero on this evidence.

## Backtest and policy

The script masks deterministic samples of non-overlapping observed blocks
within each tested duration. Compare interpolation between both endpoints,
last observed value, and same time seven days earlier when that value exists.
The weekly baseline may have fewer matched observations; its metrics are
not a paired same-sample ranking. Masked observed blocks are not an
independent sample of actual outages, so these errors cannot certify
performance on the missing intervals.

| Masked length | Linear facility MAE | Linear coolant heat MAE |
|---|---:|---:|
| 10 min | 0.72 MW | 0.95 MW |
| 20 min | 0.74 MW | 0.92 MW |
| 1 h | 1.26 MW | 1.33 MW |
| 12 h | 2.17 MW | 2.12 MW |
| 24 h | 2.52 MW | 2.38 MW |

For display or optional sensitivity only, linearly interpolate gaps with
at most three missing slots and observations on both sides. Only 13 gaps,
totaling 15 slots or 2.5 h, satisfy the policy (actual lengths are 10 and
20 minutes). The other 2,676 slots or 446 h remain missing, including the
longest gap. Do not merge estimates into observational results. The short-gap
estimates add 26.77 MWh electricity and 18.58 MWh transferred heat on these
slots; this is not a complete annual energy total.

## Re-run

```sh
python -m benchmarks.frontier_gaps /path/to/frontier.xlsx --out results
```

- `frontier-gap-ledger.csv`: all 51 intervals, all causes marked unverified per interval.
- `frontier-gap-audit.json`: machine-readable coverage, blocked-mask backtest and limits.
- `frontier-short-gap-estimates.csv`: only the 15 labeled estimates, never raw observations.
