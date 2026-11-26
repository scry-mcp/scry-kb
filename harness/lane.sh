#!/bin/zsh
# lane.sh <lane> [max slices]: run a lane's slices in order, each writer -> check -> reader -> corrector -> check.
source ${0:A:h}/lib.sh
H=$KB_HARNESS
STATE=$KB_STATE
lane=$1; max=${2:-999}; SLOTS=${KB_SLOTS:-8}
slot() { while true; do for i in $(seq 1 $SLOTS); do if mkdir $STATE/slots/$i 2>/dev/null; then echo $i; return; fi; done; sleep 20; done; }
cost() { python3 - "$1" <<'PYEND'
import json,re,sys
r=None
try:
    for l in open(sys.argv[1]):
        try: o=json.loads(l)
        except Exception: continue
        if o.get("type")=="result": r=o
except OSError: pass
# The stream's total_cost_usd prices an unknown model at Anthropic's rates; the wrapper's
# balance line is what the DeepSeek account was billed.
spend=""
try:
    for l in open(sys.argv[1].replace("stream.jsonl","stderr.log")):
        m=re.search(r"spent ([0-9.]+) USD", l)
        if m: spend=m.group(1)
except OSError: pass
print("%s\t%s\t%s" % ((r or {}).get("subtype","none"), spend, (r or {}).get("num_turns",0)))
if r: open(sys.argv[1].replace("stream.jsonl","report.md"),"w").write(r.get("result",""))
PYEND
}
step() { # role model effort cap slice-dir prompt; the run's model is DeepSeek flash at low, no cap
  local d=$5/$1; mkdir -p $d; local s=$(slot)
  (cd $d && ~/.claude/bin/claude-deepseek --print --effort low --permission-mode auto --output-format stream-json --verbose "$6" > $d/stream.jsonl 2> $d/stderr.log)
  rmdir $STATE/slots/$s
  printf '%s\t%s\t%s\t%s\n' "$(date +%Y-%m-%dT%H:%M:%S)" "${5:t}" "$1" "$(cost $d/stream.jsonl)" >> $STATE/status.tsv
}
check() { # slice-dir -> prints rc per dictionary, returns worst
  local worst=0 rc; for stem in ${(s:,:)2}; do f=$3/$stem.json
    if [ ! -f $f ]; then echo "$stem not written (carried to the next slice)"; continue; fi
    $H/rows.sh check --partial $f > $1/check-$stem.txt 2>&1; rc=$?; echo "$stem rc=$rc $(command grep TOTAL $1/check-$stem.txt)"; [ $rc -gt $worst ] && worst=$rc
  done; return $worst; }
# Prelude: finished slices whose dictionaries the tool now finds open (a kind of item added since) get a fix-up.
while IFS=$'\t' read -r l sid tree stems count emus np; do
  [ "$l" = "$lane" ] || continue
  sd=$STATE/lanes/$lane/$sid; [ -f $sd/DONE ] || continue
  check $sd $stems $np > $sd/check-prelude.txt && continue
  step fixup sonnet high 8 $sd "Read $H/mandates/fixup.md and do what it says. Slice $sid of lane $lane. The slice's folder: $sd. The dictionaries' folder: $np (dictionaries: $stems). Emulators: $emus. The check's output for each is in $sd/check-<dictionary>.txt. The folder for your own files: $sd/fixup."
  if check $sd $stems $np > $sd/check-after-fixup.txt; then
    for stem in ${(s:,:)stems}; do [ -f $np/$stem.json ] && $H/rows.sh review $np/$stem.json > $sd/review-$stem.txt 2>/dev/null; done
  else rm -f $sd/DONE; touch $sd/RED; printf '%s\t%s\t%s\trc=red\n' "$(date +%Y-%m-%dT%H:%M:%S)" "$sid" "fixup-end" >> $STATE/status.tsv; exit 1; fi
done < $STATE/slices.tsv
n=0
while IFS=$'\t' read -r l sid tree stems count emus np; do
  [ "$l" = "$lane" ] || continue
  sd=$STATE/lanes/$lane/$sid
  [ -f $sd/DONE ] && [ ! -f $sd/NOTHING ] && continue
  n=$((n+1)); [ $n -gt $max ] && break
  base="Slice $sid of lane $lane. Your slice's folder: $sd (entries.tsv is there). The dictionaries' folder: $np (dictionaries: $stems). Emulators the dictionaries declare: $emus."
  [ -f $sd/candidates.md ] && base="$base A local model copied the sources' lines into $sd/candidates.md: it is a pointer, not a source; verify every line yourself."
  [ -f $sd/refs.tsv ] && base="$base $sd/refs.tsv lists, per key, the refs of its old entry and the source functions those refs name: it is a pointer to where the code is, not a source; verify every line yourself."
  [ -f $sd/refs-defs.tsv ] && base="$base $sd/refs-defs.tsv names, per source function, the file and line where it is defined."
  [ -d $STATE/lanes/$lane/seed ] && base="$base A pilot wrote some of this lane's entries under older rules: they are in $STATE/lanes/$lane/seed/ (same file names). If an entry of your list is there, start from it and bring it to today's rules; it is not in the dictionary yet."
  [ -f $sd/writer/report.md ] || step writer sonnet high 18 $sd "Read $H/mandates/writer.md and do what it says. $base Write your measures and review files in $sd."
  check $sd $stems $np > $sd/check-after-writer.txt; echo "writer-check rc=$?" >> $sd/check-after-writer.txt
  for stem in ${(s:,:)stems}; do [ -f $np/$stem.json ] && $H/rows.sh review $np/$stem.json > $sd/review-$stem.txt 2>/dev/null; done
  python3 $H/reader_list.py $sd $np
  [ -f $sd/reader/report.md ] || step reader sonnet high 8 $sd "Read $H/mandates/reader.md and do what it says. $base The entry ids to read are the second column of $sd/reader-entries.tsv. The folder for your own files: $sd/reader."
  [ -f $sd/corrector/report.md ] || step corrector sonnet high 12 $sd "Read $H/mandates/corrector.md and do what it says. $base The reader's verdicts: $sd/reader/reader.tsv. The folder for your own files: $sd/corrector."
  check $sd $stems $np > $sd/check-final.txt; rc=$?; echo "final-check rc=$rc" >> $sd/check-final.txt
  # A slice whose writer returned nothing (a spend limit, a failed session) still passes the
  # dictionary check over the entries of earlier slices; every key of its list must be there,
  # and no phase may have ended on the account's spend-limit message.
  python3 $H/slice_complete.py $sd $np >> $sd/check-final.txt 2>&1 || rc=1
  for role in writer reader corrector; do
    [ -f $sd/$role/report.md ] || continue
    command grep -q "monthly spend limit" $sd/$role/report.md && { echo "$role ended on the spend limit" >> $sd/check-final.txt; rc=1; }
  done
  for stem in ${(s:,:)stems}; do [ -f $np/$stem.json ] && $H/rows.sh review $np/$stem.json > $sd/review-$stem.txt 2>/dev/null; done
  if [ $rc -eq 0 ]; then touch $sd/DONE; rm -f $sd/NOTHING $sd/RED; else touch $sd/RED; fi
  [ $rc -eq 0 ] && python3 $H/carry.py $lane >> $STATE/logs/carry.log 2>&1
  printf '%s\t%s\t%s\trc=%s\n' "$(date +%Y-%m-%dT%H:%M:%S)" "$sid" "slice-end" "$rc" >> $STATE/status.tsv
  [ $rc -eq 0 ] || break   # a red slice stops its lane: the next slice writes the same files
done < $STATE/slices.tsv
