# Beyond the Energy-Only Ceiling
## Conditional resource bottlenecks for hypothetical active systems

**Project NOOS | Working-paper draft, v0.2.1 | Not peer reviewed**

### Abstract
Energy-only calculations can overstate the sustained scale of hypothetical
biological, embodied and virtual systems. We present a reproducible
steady-state upper-bound model with seven simultaneous resource budgets, five
illustrative active profiles, fixed AI and industrial reservations, and an
explicit archive memory cost. In three toy scenarios, maintenance flow or heat,
rather than electrical input, is binding. These are conditional numerical
examples, not forecasts or evidence that digital consciousness is feasible.

### Method
Let Bᵢ denote the total budget for resource i and Rᵢ its reserved amount. A
fixed composition has nonnegative fractions sⱼ summing to one and uses cᵢⱼ
per active equivalent. At scale x, admissibility requires
Rᵢ + x Σⱼ sⱼcᵢⱼ ≤ Bᵢ for every i. Provided every baseline reservation
is feasible and at least one resource has positive demand, the largest
continuous x is minᵢ[(Bᵢ − Rᵢ) / Σⱼ sⱼcᵢⱼ] over positive demands.
This is not an optimization over composition and says nothing about realizable
population dynamics. Installed materials and memory are stocks; energy use and
heat rejection are powers; operations and maintenance are flows. Bio-support
slots proxy a separate capacity. The archive affects memory rather than
contributing active equivalents, and AI compute is reserved without assuming
AI personhood. Net heat is evaluated at the physical radiating surface
under a single-temperature gray-body assumption.

### Results
The balanced run falls from approximately 275,581 equivalents in a power-only
calculation to 20,430 with all constraints active; material maintenance is
limiting. The virtual-heavy run reaches 28,659 with heat limiting; the
body-heavy one reaches 17,757 with maintenance limiting. Doubling electrical
capacity alone does not raise the balanced joint limit. The modeled ceilings
are approximately 13 to 15 times smaller than the corresponding power-only
ceilings, solely under the stated toy assumptions.

### Scope and future work
Parameter choices are explicit but uncalibrated. A positive envelope neither
proves the infrastructure can be constructed nor validates any theory of
personhood, welfare, or consciousness. Mixing assumes additive costs and neglects
network overhead, correlated failures, coupled radiator material requirements,
and transient constraints. Next steps include independent validation of a
concrete reference system, joint parameter uncertainty, and separately defined
activation, archival and embodiment transitions. See the source audit and the
machine-readable inputs and outputs bundled with this draft.


### v0.2.1 validation supplement
We distinguish the continuous resource envelope from the count of fully
proportional integer bundles. The exact-mix maxima are 20,420, 28,600, and
17,740 for the three respective mixes. The next bundle fails a resource
constraint in every case. A second implementation recomputes the standard
radiative constant and validates all one-variable perturbations using
rational arithmetic. In a deterministic two-variable grid, increasing
both heat rejection and maintenance provision approximately doubles the
modeled balanced scale; increasing just one leaves the other as a bottleneck.
This is conditional numerical verification, not external or empirical validation.
See [the validation supplement](../PRE_RELEASE_REVIEW.md) for the derivation
and distinctions between physical constants and illustrative coefficients.
