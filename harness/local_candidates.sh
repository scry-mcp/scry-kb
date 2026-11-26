#!/bin/zsh
# local_candidates.sh <lane> <slice>: the local model copies each entry's official section and
# handler lines into <slice>/candidates.md, four entries a batch, for the writer to verify.
# Only for datasheets and device tables: a source-only or RBIL slice does not use it.
source ${0:A:h}/lib.sh
STATE=$KB_STATE
lane=$1; sid=$2
sd=$STATE/lanes/$lane/$sid
[ -f $sd/entries.tsv ] || { echo "no entries.tsv in $sd" >&2; exit 2; }
# The old dictionary is the fifth column of entries.tsv, one path for the whole slice.
old=$(awk -F'\t' 'NR==1{print $5}' $sd/entries.tsv)
python3 - "$sd" "$old" <<'PY' > $sd/batches.txt
import json,sys,os
sd,oldpath=sys.argv[1],sys.argv[2]
old=json.load(open(oldpath)) if os.path.isfile(oldpath) else {"entries":[]}
bykey={}
for e in old.get("entries",[]):
    refs=[]
    for s in e.get("sources",[]):
        r=s.get("ref","")
        if r: refs.append(r)
    bykey[e.get("key")]=refs
rows=[]
for line in open(f"{sd}/entries.tsv"):
    p=line.rstrip("\n").split("\t")
    key=p[2]
    rows.append(f"{key}\t"+" | ".join(bykey.get(key,[])))
for i in range(0,len(rows),4):
    print(f"BATCH {i//4+1}")
    for r in rows[i:i+4]: print(r)
PY
mkdir -p $sd/local
rm -f $sd/candidates.md
n=0
while IFS= read -r header; do
  case "$header" in
    BATCH*) n=$((n+1)); batch=$sd/local/batch-$n.txt; : > $batch; echo "$header" >> $batch;;
    *) echo "$header" >> $batch;;
  esac
done < $sd/batches.txt
for b in $sd/local/batch-*.txt(N); do
  [ -s $b ] || continue
  out=${b%.txt}.md
  [ -s $out ] && continue
  ( cd $sd/local && ~/.claude/bin/claude-local-offline --print --model qwen3.8:27b --permission-mode auto "You extract raw evidence, never write rows or sentences of your own. The entries are in $b: each line is a key, then the refs of its old entry (rbil61:FILE SECTION, dosbox-x:FILE FUNCTION/CASE). For each key: find the official section in $KB_RBIL_SRC/FILE at the line holding SECTION (grep for it) and copy it verbatim, with line numbers, from its marker to the next separator; then find the handler in $KB_DOSBOX_SRC/FILE at the function or case named (grep for it) and copy its lines verbatim with line numbers. Write $out with one block per key: the key, the file, the numbered lines. Copy text only; no paraphrase, no summary, no rows. Use Read and Grep; do not edit any source." > $b.log 2>&1 )
done
for f in $sd/local/batch-*.md(N); do [ -f "$f" ] && cat "$f"; done > $sd/candidates.md
echo "candidates.md written: $(wc -l < $sd/candidates.md 2>/dev/null || echo 0) lines"
