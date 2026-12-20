[한국어](README.md) | [English](README.en.md)

# Project NOOS 0.2.5 | Research preview

Conditional carrying capacity of hypothetical embodied and virtual systems.
This version includes a replicable seven-resource model, not a prediction,
a measurement of digital consciousness, or peer-reviewed research.

## Reproduce (Python 3.10+, standard library only)
Quick check, from this directory:

```shell
python verify.py
```

This runs the Python unit tests and compares the three bundled model outputs
against their checked-in JSON snapshots without modifying result files or downloading data.
Lean proofs and the empirical Frontier benchmark are separate checks. Use
`py -3 verify.py` on Windows if needed.

To run the historical steps separately:
```shell
python -m unittest discover -s tests -v
python -m models.capacity
python -m models.run_scenarios --output results/reproduced.json
```
Windows: substitute `py -3` for `python` if needed. Compare the generated JSON with
`results/capacity-v02.json`. The original v0.1 module remains intact.

- Inputs and units: `scenarios/capacity-v02.json`; keys in `models/multi_capacity.py`.
- Results and assumptions: `results/capacity-v02.json` and `VALIDATION.md`.
- English paper draft: `papers/working-paper-en.md`; Korean summary: `papers/working-note-ko.md`.
- Primary sources and what was checked: `literature/v02-source-audit.md`.

한국어: 전력뿐 아니라 질량, 메모리, 연산 처리량, 방열, 유지보수 자재 흐름,
생명유지 설비를 함께 제한한 예시 모형입니다. AI·산업 몫과 보관 기록은
활성 단위와 분리합니다. 논문은 영어 초안이며 수치는 가정의 결과입니다.
기존 연구 코드와 공개 전 작성자·라이선스 검토 절차는 유지했습니다.

Release status: public work in progress. No claims of peer review or physical population validation.


## v0.2.1 verification supplement
The historical v0.2.0 solver and scenario results are unchanged. See
[pre-release review](PRE_RELEASE_REVIEW.md) for the independent arithmetic
audit, exact-composition integer maxima and the remaining empirical limits.
Re-run the independent audit (do not use Python's -O flag):

```shell
python -m models.independent_audit --output results/reproduced-audit.json
```

Compare with `results/independent-audit-v021.json`. The current test suite runs 45 automated tests (including end-to-end JSON and Lean certificate reproducibility checks).

## Formal supplement (Lean 4.19.0)
The original v0.2 inputs and both numerical outputs are unchanged. See
[formal/README.md](formal/README.md) for independently checkable Lean proofs
of the generic resource theorem, three base cases and 67 sensitivity cases.
The proof files do not license or publish the project.

## v0.2.3 exact Python review
For new executions, use `python -m models.reviewed_capacity`. The earlier
entry points above are retained for historical reproduction. Read
[PHYSICAL_AND_PYTHON_REVIEW.md](PHYSICAL_AND_PYTHON_REVIEW.md) for limitations,
reproduced bugs, references and the changes to the new output schema.

## Frontier empirical benchmark (work in progress)

[Benchmark notes, provenance and commands](benchmarks/README.md) reproduce an
observational power and secondary-loop heat comparison with a pinned public
mirror of the Frontier 2023 workbook. Raw third-party data is not included.
Results do not validate the hypothetical personhood or orbital assumptions.

Project scope: work-in-progress research; not peer reviewed. AI assisted with
code, analysis and drafting. This is an early research release. See [licenses](LICENSING.md) and [citation](CITATION.md).

### Missing telemetry audit
See [gap analysis](benchmarks/FRONTIER_MISSINGNESS.md) for source evidence,
backtests and a separately labeled short-gap estimate file. Long gaps remain
missing; the core observed-only Frontier result is unchanged.

### Thermal-load replay
[Observed-segment replay](benchmarks/FRONTIER_THERMAL_REPLAY.md) estimates the
ideal storage envelope under a hypothetical constant heat-removal rate. It
preserves missing intervals and does not size cooling hardware.

### Frontier research manuscript

Read the [English draft](papers/frontier-thermal-replay-en.md) or [download the PDF](papers/frontier-thermal-replay-en.pdf). The draft is
by `ohhyeongeun` ([ORCID 0009-0007-6327-2520](https://orcid.org/0009-0007-6327-2520)),
released under CC BY 4.0. It is not peer reviewed and does not replace the earlier working paper.

Revision 2 adds a held-out chronological ordering comparison: fix the threshold
from January–September and replay October–December in observed and shuffled
order. See the [experiment code](benchmarks/frontier_order_experiment.py) and
[machine-readable results](results/frontier-order-experiment.json).
