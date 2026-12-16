# Validation / 검증

The v0.1.0 baseline ran successfully before editing: all four original tests
passed. Its four energy ceilings are 2.8710e18, 1.1484e20, 4.0194e21
and 3.4452e22 under the original assumptions; its ideal 300 K emitting
area is 8.33441605242466e21 m². These are dimensional scenario calculations,
not empirical carrying-capacity estimates. The area uses total intercepted
solar power as eventual waste heat, while the original active-unit calculation
uses delivered electrical power after conversion. If heat is rejected outside
the system or exported, the thermal boundary changes. The historical module is
preserved; new strict nonfinite-input checks are in the new module only.

## Joint fixed-mix examples

| Profile mix | Power-only equivalent ceiling | Joint equivalent ceiling | Binding constraint |
|---|---:|---:|---|
| Balanced | 275,581 | 20,430 | Maintenance material flow |
| Virtual-heavy | 384,428 | 28,659 | Heat rejection |
| Body-heavy | 260,439 | 17,757 | Maintenance material flow |

Each reported integer is the floor of the continuous fixed-mix scale,
not independently chosen integer headcounts of the profiles. Heat rejection
budget is 20.6685 MW at 50,000 m² active emitting area, 300 K, emissivity 0.90,
3 K effective background, with no incoming sunlight. Local fixed AI and industry
reserves consume 3 MW of that before the five profiles are counted.

The 42 one-at-a-time sensitivity cases are 7 resources × 6 multipliers.
For the balanced case, doubling only power leaves the result unchanged;
halving effective heat budget reduces the scale to 8,528. Doubling
maintenance flow raises the scale to 20,544 and shifts the bottleneck to heat.
These perturbations are not calibrated likelihoods or coupled engineering designs.

## Checks
Run `python -m unittest discover -s tests -v` (12 checks) and regenerate results.
Tests cover baseline regression, resource conservation across all three cases,
determinism, tied/zero constraints, invalid and unbounded inputs, fixed-reserve
infeasibility, monotone radiator area, and archive accounting.
The model permits explicit heat and power inventories by design; use a
consistent system boundary and do not add a site's power again to the separate
heat coefficients if already represented there.

## Limitations
No measured profile demands. No buildable station design, no reliability or
redundancy model, no throughput calibration, no transient ecosystem/biology
model, and no inference about personhood. The illustrative maintenance flow is a
separate resupply budget, not a deductive function of installed material stock.
Radiator material and pumps are not sized by this model; archive power and
replication costs are not included. Verify independently before publication.

