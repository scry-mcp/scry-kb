#!/bin/zsh
# second.sh <slice id> [rerun-lane]: a second corrector from the sample reader's list, then the check.
source ${0:A:h}/lib.sh
H=$KB_HARNESS; STATE=$KB_STATE
sid=$1; lane=${sid%-*}; sd=$STATE/lanes/$lane/$sid; d=$sd/corrector2; mkdir -p $d
line=$(awk -F'\t' -v s=$sid '$2==s' $STATE/slices.tsv)
[ -n "$line" ] || { echo "no slice $sid in $STATE/slices.tsv" >&2; exit 2; }
np=$(printf '%s' "$line" | cut -f7); stems=$(printf '%s' "$line" | cut -f4); emus=$(printf '%s' "$line" | cut -f6)
(cd $d && ~/.claude/bin/claude-deepseek --print --effort low --permission-mode auto --output-format stream-json --verbose "Read $H/mandates/corrector.md and do what it says. Slice $sid of lane $lane. The slice's folder: $sd (entries.tsv is there). The dictionaries' folder: $np (dictionaries: $stems). Emulators: $emus. The reader's verdicts, from a second and stricter reader: $sd/sample/reader.tsv. Most of them are sentences true in the source around the quote: the fix is a wider quote or the legend quoted, not a weaker sentence. The folder for your own files: $d." > $d/stream.jsonl 2> $d/stderr.log)
rc=0
for stem in ${(s:,:)stems}; do
  [ -f $np/$stem.json ] || continue
  $H/rows.sh check --partial $np/$stem.json > $sd/check-$stem.txt 2>&1 || rc=1
  $H/rows.sh review $np/$stem.json > $sd/review-$stem.txt 2>/dev/null
done
printf '%s\t%s\t%s\trc=%s\n' "$(date +%Y-%m-%dT%H:%M:%S)" "$sid" "corrector2-end" "$rc" >> $STATE/status.tsv
[ $rc -eq 0 ] && [ -n "$2" ] && exec $H/lane.sh $lane
