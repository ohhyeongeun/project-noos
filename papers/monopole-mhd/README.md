# 자기홀극 촉매 발전을 가정한 우주 AI 컴퓨팅

[논문 PDF](main.pdf) · [LaTeX 본문](main.tex) · [검토 전 부록](original.tex) · [Lean 검증](Review.lean)

동료심사 전 가설 연구입니다. 부록은 비교용으로 원고의 표와 주장을 보존합니다. 질량 환산과 방열 면적, 비트 소거 단위는 본문을 따릅니다. AI를 원고 정리와 계산 및 검증 코드 작성에 활용했습니다.

## 재현

XeLaTeX와 Noto Serif CJK KR, Lean 4.19.0을 설치한 환경에서 이 디렉터리에서 실행합니다.

```sh
xelatex -halt-on-error main.tex
xelatex -halt-on-error main.tex
lean Review.lean
```

Lean 정리 7개는 주어진 입력에서의 산술과 항등식을 검증합니다. 자기홀극 존재, 반응률, 장치의 구현 가능성이나 경제적 최적성은 미확정입니다.
