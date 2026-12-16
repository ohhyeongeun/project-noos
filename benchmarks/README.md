# Frontier 2023: power-to-coolant heat benchmark

**Research in progress.** This empirical benchmark checks only the electrical
input and heat transported by a specific liquid-cooled computing facility. It
does not validate space radiators, total heat dissipation, or digital-person
capacity.

## Reproduction

Use Python 3.10+; install the optional `openpyxl==3.1.5` for the workbook reader.
The original [dataset DOI](https://doi.org/10.6084/m9.figshare.24391240.v4)
is linked by [Sun et al. (2024)](https://doi.org/10.1038/s41597-024-03913-w).
Direct Figshare transfer was unavailable in the environment used for this run.
The exact analyzed file was the [public Git mirror](https://github.com/m-iml/ML-Optimization-Data-Centers/blob/main/data/Frontier%20HPC%20%26%20Facility%20Data.xlsx),
blob `971d4b337459d8ded2a4b191e336e9902d0ce2cb`; the script also verifies
SHA-256. Git mirror integrity was checked, but byte identity with the original
Figshare release was not independently verified. Raw data is not redistributed.

```sh
python benchmarks/frontier_2023.py /path/to/frontier.xlsx --output results/frontier-reproduced.json
python -m unittest discover -s tests -v
```

For a pinned mirror revision, use the repository's API or git history to
retrieve the content for the given file blob. The routine refuses a workbook
with a mismatched digest. See `results/frontier-2023.json` for machine-readable
findings.

## Method and results

Reconstruct Q for each timestamp as the sum of the three subloop values
ρ cₚ q (T_return − T_supply). Use paper coefficients 1,060 kg/m³
and 3.5 kJ/(kg·K), and convert US gallons/minute to m³/s. Read paired power
and coolant measurements in the workbook as stored. Do not impute missing
time slots or clip measured temperature differences. Align timestamps within
one second of the 10-minute grid deterministically, reject duplicates and
out-of-tolerance timestamps, and leave time zone unspecified. Timestamp
rounding affected 760 records (maximum 0.635 s). 2,691 of 52,560 scheduled
slots were absent (5.12%); 49,869 paired rows were used. This is about
448.5 h absent in the mirror, versus the paper's approximate 440 h; do not
reinterpret missing data as no demand.

| Quantity | Reconstructed / observed |
|---|---:|
| Facility electricity, mean | 12.202 MW |
| Facility electricity, 95th percentile / max | 18.391 / 28.492 MW |
| Three subloops' signed heat, mean | 9.091 MW |
| Subloops' signed heat, 95th percentile / max | 14.703 / 26.338 MW |
| Observed-slot heat / facility electricity, energy ratio | 74.503% |
| Signed reconstruction MAE vs published workbook heat | 4.10 kW |
| Signed reconstruction largest absolute workbook residual | 1.615 MW |

We also recovered the workbook's derived-column convention numerically:
clip negative subloop heat to zero before summing, and use 3.785 L per US
gallon. That reproduces the published column across every paired row within
1.1e−14 MW. In the largest discrepancy the two negative subloop flows of heat
are omitted by the workbook convention; the signed balance deliberately
retains them. Numerical agreement is not an independent validation of sensors
or of liquid thermophysical properties.

The 0.745 fraction is for the measured boundary and observed slots. The
remainder cannot be assigned to any specific sink or called a heat loss
without an independent closed energy balance. 68 signed estimates were
negative, and four exceeded contemporaneous facility electrical load;
do not silently remove those points. Investigate measurement timing, offsets,
flow conventions, or transients before design use. The published heat column
itself is derived from the measurement channels, not independent calorimetry.

A simple fixed ratio fitted on January–September (0.7476) is a held-out
benchmark, not a physical model. For October–December MAE drops from 3.310 MW
(heat equals concurrent facility electrical power) to 1.523 MW. Do not transfer
this coefficient to another facility or into the orbital NOOS scenario.

한국어: 발전·전력과 냉각수의 열은 서로 다른 경계에서 측정된다.
이 분석은 실제 설비의 냉각수로 전달된 열을 재계산할 뿐이며, 남은 열의
도착점, 우주 방열판, 가상 인구 수용력은 검증하지 않는다.
