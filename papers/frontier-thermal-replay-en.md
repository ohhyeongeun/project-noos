# Peak Heat Is Not Enough: A Gap-Aware Thermal Backlog Replay of the Frontier Supercomputer
**ohhyeongeun** · [ORCID: 0009-0007-6327-2520](https://orcid.org/0009-0007-6327-2520)
Project NOOS · Research manuscript draft, revision 2 · First posted 16 December 2026 · Not peer-reviewed

License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [PDF version](frontier-thermal-replay-en.pdf). AI assisted drafting, coding and analysis.

Keywords: high-performance computing; liquid cooling; waste heat; thermal buffering; missing data; reproducibility

## Abstract
Cooling capacity chosen from a load percentile limits how often that capacity is exceeded, but the percentile does not describe how much heat accumulates during sustained exceedance. We apply a deterministic, ten-minute thermal backlog model to 49,869 retained observations of a reconstructed secondary-loop heat load from the published 2023 Frontier dataset. The replay uses 52 contiguous observed segments and neither imputes nor zero-fills 2,691 missing slots. At a constant removal capacity of 14.703 MW, the observed 95th percentile, the largest ideal backlog was 59.71 MWh and the longest continuous exceedance lasted 230 minutes. At 20 MW these quantities fell to 5.98 MWh and 100 minutes. An ideal 10 MWh buffer gave a numerical bracket of 19.10576–19.10657 MW for the minimum constant removal capacity in this replay. In a separate temporal holdout, capacity fixed at the January–September p95 (14.859 MW) yielded 57.24 MWh in actual fourth-quarter order, versus 2.75 MWh median across 999 within-month permutations of the same readings. These estimates characterize observed thermal stress under an optimistic segment initialization and an idealized heat balance. They do not establish annual reliability, installed hardware requirements or the performance of a heat recovery system.

## 1. Introduction
Liquid-cooled high-performance computing (HPC) systems provide a time-varying source of low-grade heat. The Frontier data descriptor documents the facility's cooling topology and provides time-resolved measurements that support waste-heat studies [1,2]. A capacity selected using a marginal load summary, such as the mean or 95th percentile, does not tell an operator how long excess heat persists. The same readings arranged in a different order have the same percentile, yet can generate a different accumulated backlog.

This study estimates how much load would exceed a hypothetical constant removal capacity when heat may carry over between successive time bins. The contribution is a reproducible application to a public Frontier trace, an explicit treatment of gaps, and a capacity–buffer trade-off computed only over the observed segments. The positive-part recurrence is a standard queueing construction [3]; the contribution is not a new queueing theorem.

## 2. Data and measurement boundary
The source is the 2023 Frontier workbook described by Sun et al. [1] and archived by Grant et al. [2]. We used a pinned public mirror of the workbook. The analyzed copy has SHA-256 56a48dd66382896890dfc2e4940ec90f894bb85795ee8e85ea2708dda05796bf. The analyzed file’s MD5 (`f1832f7215e529f12f38d4087620d6e2`) matches the checksum published by the [Figshare v4 API](https://api.figshare.com/v2/articles/24391240/versions/4); the canonical file was not separately downloaded for bytewise comparison. Code and file provenance are fixed by the repository commit cited in [4]; the input workbook is not redistributed with the code.

The load proxy is the sum of signed heat-transfer rates reconstructed for three secondary cooling subloops from flow and supply–return temperature differences. For this replay only, 68 negative net samples are set to zero. The signed observational balance is unchanged. The resulting series is a proxy for the monitored cooling boundary, not total facility electricity, all heat generated, or heat recoverable at a useful temperature.

The ten-minute grid has 52,560 slots. Of these, 49,869 are observed and 2,691 (5.12%, or 448.5 hours) are missing, yielding 52 uninterrupted segments. The source describes maintenance and outages as causes of missing data at the dataset level; it does not assign a cause to each gap. The main replay does not assume missingness is random and does not reconstruct loads across gaps. This separates evidence from assumptions about unobserved operation.

## 3. Model and verification
Let qₜ ≥ 0 denote the load in MW in ten-minute bin t, C ≥ 0 the constant removal capacity in MW, and Δ = 1/6 hour. Each segment starts with empty ideal storage. Its end-of-bin backlog is

`E₀ = 0; Eₜ = max(0, Eₜ₋₁ + Δ(qₜ − C))`.

Unused removal capacity is discarded when no backlog remains. There is no limit on how quickly the ideal buffer can accept heat, other than the modeled input, and no storage losses. Each observed bin represents an interval average in the model; it does not resolve shorter spikes.

For S₀ = 0 and Sₜ = Δ∑ᵢ₌₁ᵗ(qᵢ − C), induction gives Eₜ = Sₜ − min₀≤ⱼ≤ₜ Sⱼ. The induction step takes the maximum of zero and Sₜ minus the previous prefix minimum; this is equivalent to including Sₜ itself in that minimum. Thus the peak backlog equals the maximum positive cumulative excess over any contiguous interval within an observed segment. Increasing C reduces each nonempty interval sum, so the maximum is nonincreasing. This permits bisection for the minimum C that keeps the peak at or below a given ideal storage ceiling; the reported upper endpoint is feasible in the replay.

The implementation cross-checks each reported capacity against an independent prefix-minimum calculation and checks both formulations against exhaustive interval enumeration on small synthetic traces [4]. The published code archive passed 35 software tests in a prior verification. These tests check implementation, not the physical validity of the idealized model. Continuous exceedance means consecutive bins with qₜ > C; it does not include subsequent time spent clearing accumulated heat at qₜ ≤ C.

### 3.1 Chronological split and ordering comparison

The descriptive full-year replay above uses a full-year percentile. For the separate comparison, we fixed the constant removal capacity at the inclusive 95th percentile of the clipped reconstructed load from January through September 2023 (36,621 observed bins; 2,691 missing). We evaluated only the subsequent October–December window (13,248 bins; one uninterrupted observed segment in this workbook), starting with zero backlog at the split. No fourth-quarter measurement was used to choose the comparison capacity.

We compared the observed order against 999 seeded permutations that shuffle the values within each observed segment. A second scheme uses 999 separate permutations that shuffle within each segment–calendar-month intersection, preserving month-specific load distributions. In both schemes timestamps, gaps, and the multiset of loads within each stratum are fixed; permutation strata do not reset the queue at month boundaries. Both schemes preserve the holdout mean, 95th percentile, and count of bins above the fixed capacity. The holdout has no gaps, so the empirical comparison does not test how a real outage affects backlog. Permutations represent a hypothetical loss of short-term ordering, not realizable cooling schedules.

## 4. Results
Table 1. Constant removal capacity, maximum ideal backlog, and longest continuous exceedance across observed segments.

| Constant removal capacity | Maximum ideal backlog | Longest continuous exceedance |
| --- | ---: | ---: |
| 9.091 MW (observed mean) | 858.69 MWh | 16 h 40 min |
| 14.703 MW (observed p95) | 59.71 MWh | 3 h 50 min |
| 15 MW | 55.00 MWh | 3 h 50 min |
| 18 MW | 14.98 MWh | 2 h 10 min |
| 20 MW | 5.98 MWh | 1 h 40 min |
| 22 MW | 1.97 MWh | 1 h 10 min |

The backlog at 20 MW was roughly one tenth of that at the observed p95. In the zero-buffer case, the capacity must match the largest observed bin, approximately 26.338 MW. For a 10 MWh ideal buffer, the inverse calculation gives the bracket 19.10576–19.10657 MW. This bracket describes numerical resolution of the inverse calculation, not sensor precision or a confidence interval. None of these results extrapolate beyond the retained trace.

### 4.1 Same loads, different order

The January–September threshold was **14.859 MW**; the fourth-quarter load's own p95 was 14.037 MW. At the training threshold, 480 of 13,248 holdout bins (3.62%) exceeded capacity in the observed and every shuffled series.

**Table 2.** Fourth-quarter chronological replay versus permutation reference distributions. Values for each permutation scheme are based on 999 draws. Bracketed values are the 5th and 95th percentiles of the simulated metric, not confidence intervals.

| Holdout order | Peak backlog, MWh: median [p05, p95] | Longest continuous exceedance, minutes: median [p05, p95] |
| --- | ---: | ---: |
| Actual chronology | 57.24 | 230 |
| Shuffle within segment | 2.26 [1.91, 3.04] | 20 [20, 30] |
| Shuffle within segment and month | 2.75 [2.19, 3.64] | 30 [30, 40] |

Even the largest month-stratified shuffled peak was only 5.47 MWh (and the longest shuffled exceedance was 70 minutes); none of the 999 realizations in either scheme reached the observed peak or streak. The actual peak was about 20.8 times the month-stratified shuffle median. These are descriptive comparisons against an artificial ordering reference, not a preregistered hypothesis test, a causal estimate or a future failure probability.

## 5. Discussion and limitations
The relevant quantity for temporary buffering is cumulative excess energy. For example, a constant excess of 2 MW over three hours causes 6 MWh of accumulation if the buffer starts empty. Six isolated one-hour events of 1 MW each could instead require just 1 MWh if the buffer fully drains between events. Both deliver the same total excess energy, but the needed buffer in the model depends on when that excess arrives and how much removal capacity is available between events.

Resetting to zero after a gap makes the result optimistic: for the same observed loads and removal rule, starting a segment with a nonnegative backlog can only increase or preserve its trajectory relative to an empty start. The reported peak is therefore a lower bound on the peak at observed times under that same model if real initial backlogs are positive. It is not a bound on the real facility's temperature, heat recovery, or annual reliability. Missing slots and within-bin peaks can change any full-year result. No absolute error or safety margin follows from the observed percentiles.

An operational design would also need measured temperatures, hydraulic and heat exchanger constraints, realistic buffer charge and discharge limits, temperature-dependent recovery, parasitic power, failure scenarios, and independent validation. The study uses one site and year, does not model a specific cooler or heat store, and does not infer capacity for other facilities. The ordering comparison is retrospective and from the same site and year. Its quarter was selected after the full-year data were available. Month-stratified permutations still erase hourly and daily structure and depend on exchangeability only as a hypothetical reference, not as a claim about physical load. A next analysis should report bounded gap scenarios and evaluate selected capacities on a separate site or year.

## 6. Conclusion
For the observed Frontier trace, a 95th-percentile constant removal capacity left a 59.71 MWh modeled thermal backlog. Tracking the chronological load, including the duration and clustering of exceedances, reveals stress that a percentile alone cannot quantify. In a same-site temporal holdout, keeping the marginal load distribution fixed while scrambling order substantially reduced the peak in this model. The reproducible balance is useful for screening candidate capacity–buffer combinations before a more detailed engineering evaluation.

## Reproducibility
Run the following commands from the pinned repository with the documented input workbook and Python dependencies:

```sh
python -m benchmarks.frontier_thermal_replay /path/to/pinned-frontier.xlsx --output results/frontier-thermal-replay.json
python -m benchmarks.frontier_order_experiment /path/to/pinned-frontier.xlsx --output results/frontier-order-experiment.json
python -m unittest discover -s tests -v
```

The checksum-matched copy was used to produce both tables. See [the comparison output](../results/frontier-order-experiment.json) for seeds, counts, distributions and all simulated metrics. The [first manuscript revision](https://github.com/ohhyeongeun/project-noos/blob/34a803956f2f5700df3d389fa01ac31c20206470/papers/frontier-thermal-replay-en.md) remains available. The thermal replay is not Lean-verified.

## References
1. Sun, J., Gao, Z., Grant, D., Nawaz, K., Wang, P., Yang, C.-M., Boudreaux, P., Kowalski, S., & Huff, S. (2024). Energy dataset of Frontier supercomputer for waste heat recovery. Scientific Data, 11, 1077. https://doi.org/10.1038/s41597-024-03913-w

2. Grant, D., Gao, Z., Kowalski, S., Sun, J., Nawaz, K., Wang, P., Yang, C.-M., Boudreaux, P., & Huff, S. (2024). Dataset of Frontier supercomputer (version 4) [Data set]. Figshare. https://doi.org/10.6084/m9.figshare.24391240.v4

3. Lindley, D. V. (1952). The theory of queues with a single server. Mathematical Proceedings of the Cambridge Philosophical Society, 48(2), 277–289. https://doi.org/10.1017/S0305004100027638

4. ohhyeongeun. (2026). Project NOOS, v0.2.5: Frontier observed-segment thermal replay [Software and technical documentation]. GitHub. https://github.com/ohhyeongeun/project-noos/tree/7e1ad8e25577cb558a9d1c3d1ea0c91674fbf64b

