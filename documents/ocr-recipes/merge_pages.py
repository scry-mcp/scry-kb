"""Pick, per page, the OCR pass whose text holds more dictionary words; write the page list and the qpdf page spec."""
import re, sys
from pathlib import Path
d = Path.home() / ".local/state/scry/documents"
words = {w.strip().lower() for w in open("/usr/share/dict/words", encoding="latin-1")}
def pages(name):
    return (d / name).read_text(encoding="utf-8").split("\f")[:-1]
a = pages("SegaGenesis-SoftwareManual.psm3.raw.txt")
b = pages("SegaGenesis-SoftwareManual.psm6.raw.txt")
assert len(a) == len(b) == 159, (len(a), len(b))
def score(t):
    return sum(1 for w in re.findall(r"[A-Za-z]{3,}", t) if w.lower() in words)
rows, spec = [], []
for n, (x, y) in enumerate(zip(a, b), 1):
    sx, sy = score(x), score(y)
    keeps_registers = len(re.findall(r"REG\.? ?#", y)) >= len(re.findall(r"REG\.? ?#", x))
    pick = "psm6" if sy >= 1.15 * sx and keeps_registers else "psm3"
    rows.append(f"{n}\t{pick}\tpsm3={sx}\tpsm6={sy}")
    spec.append((pick, n))
(d / "SegaGenesis-SoftwareManual.pages.txt").write_text("\n".join(rows) + "\n", encoding="utf-8")
print("psm6 pages:", [n for p, n in spec if p == "psm6"])
print("count psm3", sum(1 for p, _ in spec if p == "psm3"), "psm6", sum(1 for p, _ in spec if p == "psm6"))
