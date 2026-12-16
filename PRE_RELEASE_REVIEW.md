# Independent verification and pre-release limits | v0.2.1

## What is being bounded?

A steady-state **active-system equivalent** under a specified composition and
constant per-profile costs. The bound is mathematically tight for this additive
budget system; it is not a bound on the physical universe, a forecast, or an
estimate of persons. Some physical constraints have been omitted, while some
chosen costs could be too high. Consequently, one cannot infer which way the
toward-reality error goes. Archived records add a storage reservation, not
persons or active workloads. AI and industry are fixed reservations, not
proportional growth models.

With total budgets B, fixed reservations R, and per-equivalent demand d, the
feasible set is x >= 0 and R_i + x*d_i <= B_i for every i. If any reservation
exceeds its budget, even x=0 is infeasible. A resource with zero active demand
does not constrain x once its reservation fits. Otherwise, intersect the
intervals [0,(B_i-R_i)/d_i] over strictly positive demands. An exact rational
mix w requires counts x*w_j to be integers; therefore x must be a multiple of
the least common multiple of the reduced denominators of w. Floor(x) from the
continuous problem is not in general this feasible integer total.

## Independent verification

The second implementation imports neither the solver nor its radiation
function. It parses the input decimals as rational numbers, derives sigma
from the SI defining constants k_B, h and c, and recomputes all three cases and
42 existing one-at-a-time perturbations. To check the integer problem it uses
monotone feasibility and binary search, then verifies the next whole bundle
violates at least one budget. This cross-validates the arithmetic, not the
choice of inputs. In the radiation check pi and the final sigma evaluation
use 50-digit Decimal precision; production and independent results are
compared within a 5e-10 relative tolerance.

| Scenario | Continuous equivalent limit | Largest exact-mix integer total | Next bundle exceeds |
|---|---:|---:|---|
| Balanced | 20,430.11 | 20,420 | Maintenance flow |
| Virtual-heavy | 28,659.39 | 28,600 | Heat rejection |
| Body-heavy | 17,757.01 | 17,740 | Maintenance flow |

Source constants: [BIPM SI defining constants](https://www.bipm.org/en/measurement-units/si-defining-constants)
and [NIST 2022 CODATA](https://physics.nist.gov/cuu/pdf/wallet_2022.pdf).
Their values support the physical constant, not any of the assumed workload,
radiator, material or maintenance inputs. The maintenance rate of 1 kg/s is
86.4 tonnes/day on a 24-hour day, and is an illustrative budget, not a
measurement of available resupply.

## Two-variable sensitivity

The balanced case was recomputed on a 5 × 5 grid. Vary only the *budget*
for heat rejection and maintenance flow by factors 0.5, 0.75, 1, 1.5, and 2;
keep all reservations and per-unit costs fixed. Doubling heat alone changes
nothing (20,430 equivalent units); doubling maintenance alone gives 20,545, to
nearest integer; doubling both gives 41,935. These are continuous equivalents
rounded for the comparison, not feasible integer headcounts. This is a grid
of counterfactual budgets, not a probability model or confidence interval.
A physical design may couple radiator materials, pump power and available
resupply. The grid does not establish that these simultaneous budget changes
can be built.

## Explicit system boundary

In all v0.2.0 scenarios: electricity available is a ceiling, not power that
is continuously generated. The electricity actually used by modeled workloads
and reservations is assumed to become local heat in steady state. The assumed
240 MW of available power therefore is not an additional 240 MW of heat.
Radiator flux assumes a single effective temperature and background with no
direct insolation; conversion losses, exported energy, transient storage,
and component-level radiator requirements are not modeled for the illustrative
site. Historical v0.1 is a different, deliberately stated boundary:
all intercepted solar power becomes modeled waste heat.

## Before public release

- Publish as a conditional model and toy benchmark, not a prediction or a
  measurement of personhood, cognition, or biological viability.
- Keep explicit: primary sources establish only the cited physical constants
  and conceptual boundaries; empirical workload/maintenance calibration and
  independent human review remain open. One useful next study is a documented
  reference site with observable electrical load, heat balance and maintenance
  flow, clearly separate from any hypothetical digital human assumptions.
- Review the exact public file list and author/citation metadata, disclose AI
  assistance and confirm licensing of original code, text and data. No external
  publication or licensing action is included in this private review.

