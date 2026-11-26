"""recheck.py: run rows check --partial over every finished slice's dictionaries; print the exit code and new open items."""
import csv
import glob
import os
import subprocess

import kb_paths

STATE = str(kb_paths.STATE)
HERE = os.path.dirname(os.path.abspath(__file__))
rows = {r[1]: r for r in csv.reader(open(f"{STATE}/slices.tsv"), delimiter="\t")}
seen = {}
for done in sorted(glob.glob(f"{STATE}/lanes/*/*/DONE")):
    sd = os.path.dirname(done); sid = os.path.basename(sd); r = rows[sid]
    for stem in r[3].split(","):
        f = f"{r[6]}/{stem}.json"
        if f in seen or not os.path.isfile(f): continue
        p = subprocess.run([os.path.join(HERE, "rows.sh"), "check", "--partial", f], capture_output=True, text=True)
        open(f"{sd}/recheck-{stem}.txt", "w").write(p.stdout + p.stderr)
        total = [l for l in p.stdout.splitlines() if l.startswith("TOTAL")]
        seen[f] = p.returncode
        print(sid, stem, "rc", p.returncode, total[-1] if total else "")
