# NOOS formal verification | Lean 4.19.0

This supplement verifies arithmetic statements *conditional on the input model*.
It does not establish feasibility in the real world, validate the workload
assumptions or formally verify the Python implementation end-to-end.

- `CapacityCore.lean`: every positive-cost resource imposes its own quotient
  bound; zero-cost rows only require the fixed reserve to fit. Feasibility is
  downward closed. A feasible natural-number count followed by an infeasible
  count proves maximality. A feasible ratio with one saturated positive-demand
  resource proves rational optimality by cross multiplication.
- `ScenarioCertificates.lean`: the base scenarios have a maximum over
  nonnegative rational scales with positive denominator. For the exact
  fixed-mix integer problem, a specific profile forces total counts to be
  divisible by the primitive bundle size. Every resource fits at the maximum,
  and one fails at the next bundle.
- `SensitivityCertificates.lean`: 42 single-resource + 25 two-resource
  perturbations, each certified with an exact rational optimum.
- `generate_*.py`: read the original scenario JSON as exact decimals,
  clear denominators independently per resource and emit Lean theorem
  statements; compare names and reported numerical values to the existing
  results. The comparison and translation scripts are not formally verified.
  Python's output alone cannot make Lean accept a false statement.

| Scenario | Exact-mix max | Bundle size |
|---|---:|---:|
| Balanced | 20,420 | 20 |
| Virtual-heavy | 28,600 | 100 |
| Body-heavy | 17,740 | 20 |

**Scope and assumptions.** The rational heat budget uses the v0.2 model's
finite decimal approximation, sigma = 5.670374419e-8, and exact decimal
arithmetic, not an assertion about the exact physical constant. This
does not prove equivalence to floating-point behavior for every possible
input. `by decide` reduces arithmetic via Lean; no `sorry` or
`native_decide` in the proofs. The generic quotient result uses the standard
Lean dependencies printed in the run log; "no incomplete proofs" is not a
claim that no foundational axioms are used.

## Reproduce

With Lean 4.19.0 and Python 3.10+ (no Mathlib), from this `formal` directory:

```sh
bash check.sh
```

If using a directly downloaded Lean binary rather than elan, set
`LEAN=/path/to/lean bash check.sh`. On PowerShell, build and check in this order:

```powershell
lean -o CapacityCore.olean CapacityCore.lean
$env:LEAN_PATH = (Get-Location).Path
lean ScenarioCertificates.lean
lean SensitivityCertificates.lean
```

The shell workflow also regenerates both generated proof files into a temporary
directory and checks for differences. It proves the shipped files and confirms
the build reports 81 printed theorem dependency summaries. See
`lean-verification.log` for the actual run.

한국어: 지정한 가정 안에서 상한과 그 최대성을 확인했습니다. 실물 설비의
가능성, 미래 인구 수, 의식이나 사람 수를 검증한 것은 아닙니다.

