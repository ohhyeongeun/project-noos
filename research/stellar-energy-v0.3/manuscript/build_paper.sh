#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
pandoc paper.md -s --mathml --css=print.css -o paper.html
pandoc paper.md -s -t latex -V CJKmainfont="Noto Serif CJK KR" -V mainfont="Latin Modern Roman" -o paper.tex
python3 - <<'PY'
from pathlib import Path
p=Path("paper.tex")
s=p.read_text().replace(r"\begin{document}",r"\usepackage{float}"+"\n"+r"\begin{document}").replace(r"\begin{figure}",r"\begin{figure}[H]")
p.write_text(s)
PY
tectonic -X compile paper.tex --outdir ..
