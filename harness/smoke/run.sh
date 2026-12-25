#!/bin/zsh
# smoke/run.sh: one case per lane and table script, against a throwaway KB_STATE and fake trees.
# It starts no model and touches no real lane. The four cases that need scry_core read the
# real trees read-only.
H=${0:A:h:h}
T=$(mktemp -d "${TMPDIR:-/tmp}/kb-smoke.XXXXXX") || { print "BLOCKED no temp dir"; exit 2 }
trap 'rm -rf "$T"' EXIT
S=$T/state; SRC=$T/sources; TR=$T/trees
mkdir -p $S/lanes $S/slots $S/logs; : > $S/status.tsv; : > $S/slices.tsv
mkdir -p $SRC/sources/mame-mame0289 $SRC/sources/rbil61 $SRC/documents
DX=$TR/scry-dosbox-x/src/scry_dosbox_x
mkdir -p $DX/knowledge_rows $DX/knowledge_index
mkdir -p $TR/scry-core/src/scry_core/knowledge_index
mkdir -p $TR/scry-mame/src/scry_mame/knowledge_rows
mkdir -p $TR/dosbox-x-presence
F=$DX/knowledge_rows
print -r -- '{"format":"scry-knowledge/2","scope":"test","kind":"dict","entries":[
 {"key":"0x10","name":"ten","regions":[],"rows":[],"closed":[]},
 {"key":"0x10..0x12","name":"range","regions":[],"rows":[],"closed":[]}]}' > $F/t.json
print -r -- '{"format":"scry-knowledge/2","scope":"test","kind":"dict","entries":[
 {"key":"0x20","access":"read","name":"read only","regions":[],"rows":[],"closed":[]}]}' > $F/a.json
print -r -- '{"format":"scry-knowledge/2","scope":"test","kind":"dict","entries":[
 {"key":"0x20","access":"read","name":"read","regions":[],"rows":[],"closed":[]},
 {"key":"0x20","access":"write","name":"write","regions":[],"rows":[],"closed":[]}]}' > $F/b.json
export KB_STATE=$S KB_SOURCES=$SRC KB_TREES=$TR
ok=0 bad=0
check_case() { # name rc wanted [needle] [out]
  local name=$1 rc=$2 want=$3 needle=$4 out=$5
  if [ "$rc" -ne "$want" ]; then print "FAIL $name (rc $rc, wanted $want)"; bad=$((bad+1)); return; fi
  if [ -n "$needle" ] && ! print -r -- "$out" | command grep -q -- "$needle"; then
    print "FAIL $name (no '$needle')"; bad=$((bad+1)); return; fi
  print "PASS $name"; ok=$((ok+1))
}
slice() { mkdir -p "$1"; }

# slice_complete: exact, ranged, missing, merged, a phantom covering, and a register's two accesses.
SD=$S/lanes/dx-test/dx-test-01; slice $SD
printf 't\t01\t0x10\n' > $SD/entries.tsv
out=$(python3 $H/slice_complete.py $SD $F 2>&1); check_case slice_complete/present $? 0 "all entries written" "$out"
printf 't\t01\t0x11\n' > $SD/entries.tsv
out=$(python3 $H/slice_complete.py $SD $F 2>&1); check_case slice_complete/ranged $? 0 "all entries written" "$out"
printf 't\t01\t0x99\n' > $SD/entries.tsv
out=$(python3 $H/slice_complete.py $SD $F 2>&1); check_case slice_complete/missing $? 1 "missing" "$out"
printf 't\t0x99\t0x10..0x12\n' > $SD/merged.tsv
out=$(python3 $H/slice_complete.py $SD $F 2>&1); check_case slice_complete/merged $? 0 "all entries written" "$out"
printf 't\t0x99\t0x77\n' > $SD/merged.tsv
out=$(python3 $H/slice_complete.py $SD $F 2>&1); check_case slice_complete/phantom $? 1 "missing" "$out"
printf 'a\t0x20\t0x20\n' > $SD/entries.tsv; rm -f $SD/merged.tsv
out=$(python3 $H/slice_complete.py $SD $F 2>&1); check_case slice_complete/one-access $? 0 "all entries written" "$out"
printf 'b\t0x20\t0x20\n' > $SD/entries.tsv
out=$(python3 $H/slice_complete.py $SD $F 2>&1); check_case slice_complete/two-access $? 0 "all entries written" "$out"

# carry: an unfinished key moves; a ranged or merged key does not.
SLC=$S/lanes/dx-carry/dx-carry-01; slice $SLC; : > $SLC/DONE
printf 't\t01\t0x10\nt\t99\t0x99\n' > $SLC/entries.tsv
printf 'dx-carry\tdx-carry-01\tdx\tt\t1\tdoc\t%s\n' $F >> $S/slices.tsv
out=$(python3 $H/carry.py dx-carry 2>&1); check_case carry/moves $? 0 "carried 1 to dx-carry-02" "$out"
[ "$(cat $S/lanes/dx-carry/dx-carry-02/entries.tsv 2>/dev/null)" = "t	99	0x99" ] \
  && { print "PASS carry/list"; ok=$((ok+1)); } || { print "FAIL carry/list"; bad=$((bad+1)); }
SLC=$S/lanes/dx-merge/dx-merge-01; slice $SLC; : > $SLC/DONE
printf 't\t99\t0x99\n' > $SLC/entries.tsv; printf 't\t0x99\t0x10..0x12\n' > $SLC/merged.tsv
printf 'dx-merge\tdx-merge-01\tdx\tt\t1\tdoc\t%s\n' $F >> $S/slices.tsv
python3 $H/carry.py dx-merge >/dev/null 2>&1
[ "$(cat $SLC/CARRIED 2>/dev/null)" = "0" ] \
  && { print "PASS carry/merged"; ok=$((ok+1)); } || { print "FAIL carry/merged"; bad=$((bad+1)); }
SLC=$S/lanes/dx-range/dx-range-01; slice $SLC; : > $SLC/DONE
printf 't\t01\t0x11\n' > $SLC/entries.tsv
printf 'dx-range\tdx-range-01\tdx\tt\t1\tdoc\t%s\n' $F >> $S/slices.tsv
python3 $H/carry.py dx-range >/dev/null 2>&1
[ "$(cat $SLC/CARRIED 2>/dev/null)" = "0" ] \
  && { print "PASS carry/ranged"; ok=$((ok+1)); } || { print "FAIL carry/ranged"; bad=$((bad+1)); }

# consolidate: a lane's dictionary lands in its tree.
CP=$S/lanes/dx-cons/pkg; mkdir -p $CP/knowledge_rows $CP/knowledge_index
printf '{"scope":"test","kind":"dict","entries":[]}' > $CP/knowledge_rows/c1.json
out=$(python3 $H/consolidate.py dx 2>&1); check_case consolidate/copies $? 0 "copied 1" "$out"
[ -f $F/c1.json ] && { print "PASS consolidate/landed"; ok=$((ok+1)); } || { print "FAIL consolidate/landed"; bad=$((bad+1)); }

# sync_lanes: the settled dictionary goes back into the lane.
SY=$S/lanes/dx-sync/pkg; mkdir -p $SY/knowledge_rows
OLD='{"scope":"old","kind":"d","entries":[]}'; NEW='{"scope":"new","kind":"d","entries":[]}'
printf '%s' "$OLD" > $SY/knowledge_rows/s1.json; printf '%s' "$NEW" > $F/s1.json
python3 $H/sync_lanes.py >/dev/null 2>&1
[ "$(cat $SY/knowledge_rows/s1.json)" = "$NEW" ] \
  && { print "PASS sync_lanes/copies"; ok=$((ok+1)); } || { print "FAIL sync_lanes/copies"; bad=$((bad+1)); }

# seal --dry: exact, ranged and merged keys all resolve to their covering entries.
SE=$S/lanes/dx-seal/dx-seal-01; slice $SE; : > $SE/DONE
printf 't\t01\t0x10\nt\t02\t0x11\nt\t99\t0x99\nb\t03\t0x20\n' > $SE/entries.tsv; printf 't\t0x99\t0x10..0x12\n' > $SE/merged.tsv
out=$(python3 $H/seal.py dx --dry 2>&1); check_case seal/dry $? 0 "test:dict:0x10..0x12" "$out"
for want in test:dict:0x10 test:dict:0x20:read test:dict:0x20:write; do
  print -r -- "$out" | command grep -q -- "$want" \
    && { print "PASS seal/$want"; ok=$((ok+1)); } || { print "FAIL seal/$want"; bad=$((bad+1)); }
done

# reader_list: the list holds the ids that exist, ranged and merged alike, never a phantom.
RL=$S/lanes/dx-rl/dx-rl-01; slice $RL
printf 't\t01\t0x11\n' > $RL/entries.tsv
python3 $H/reader_list.py $RL $F
out=$(cat $RL/reader-entries.tsv)
check_case reader_list/ranged 0 0 "test:dict:0x10..0x12" "$out"
RL=$S/lanes/dx-rlm/dx-rlm-01; slice $RL
printf 't\t99\t0x99\n' > $RL/entries.tsv; printf 't\t0x99\t0x10..0x12\n' > $RL/merged.tsv
python3 $H/reader_list.py $RL $F
out=$(cat $RL/reader-entries.tsv)
check_case reader_list/merged 0 0 "test:dict:0x10..0x12" "$out"
print -r -- "$out" | command grep -q "test:dict:0x99" \
  && { print "FAIL reader_list/no-phantom"; bad=$((bad+1)); } || { print "PASS reader_list/no-phantom"; ok=$((ok+1)); }
printf 'dictionary\tlisted key\tcovering entry key\nt\t0x99\t0x10..0x12\n' > $RL/merged.tsv
python3 $H/reader_list.py $RL $F
out=$(cat $RL/reader-entries.tsv)
print -r -- "$out" | command grep -q "dictionary" \
  && { print "FAIL reader_list/no-header"; bad=$((bad+1)); } || { print "PASS reader_list/no-header"; ok=$((ok+1)); }

# lane.sh: a lane that slices.tsv does not hold starts, writes nothing.
before=$(wc -l < $S/status.tsv)
out=$($H/lane.sh nosuch 999 2>&1); rc=$?
after=$(wc -l < $S/status.tsv)
check_case lane/unknown $rc 0 "" "$out"
[ "$before" = "$after" ] && { print "PASS lane/writes-nothing"; ok=$((ok+1)); } || { print "FAIL lane/writes-nothing"; bad=$((bad+1)); }

# second.sh: an unknown slice is refused before a model starts.
out=$($H/second.sh dx-nope-99 2>&1); check_case second/unknown $? 2 "no slice" "$out"

# local_candidates.sh: no entries means no model call and an empty candidates.md.
LC=$S/lanes/dx-lc/dx-lc-01; slice $LC; : > $LC/entries.tsv
out=$($H/local_candidates.sh dx-lc dx-lc-01 2>&1); check_case local_candidates/empty $? 0 "candidates.md written:" "$out"

# restamp: a cited line the move shifts down one is reported as moved, with its new lines.
RSOLD=$SRC/sources/mame-mame0289/src/x.cpp; RSNEW=$T/newmame/src/x.cpp
mkdir -p "${RSOLD:h}" "${RSNEW:h}"
printf '%s\n' 'int outer(void) {' '  return 1;' '}' '/* cite */' 'int inner(int x) {' \
  '  return x + 1;' '}' > $RSOLD
printf '%s\n' 'int outer(void) {' '  int added;' '  return 1;' '}' '/* cite */' \
  'int inner(int x) {' '  return x + 1;' '}' > $RSNEW
RSD=$TR/scry-core/src/scry_core/knowledge_rows; mkdir -p $RSD
python3 - "$RSOLD" "$RSD/r.json" <<'PY'
import hashlib, json, pathlib, sys
lines = pathlib.Path(sys.argv[1]).read_text().splitlines()
sha = hashlib.sha256(" ".join(" ".join(l.split()) for l in lines[3:6]).encode()).hexdigest()
doc = {"format": "scry-knowledge/2", "dictionary": "r", "title": "t", "kind": "call",
       "scope": "test", "covers": "a test", "source": "emulator",
       "entries": [{"key": "0x21", "name": "a call", "rows": [
           {"n": "1", "on": "is", "of": "mame", "text": "a row the smoke made",
            "quotes": [{"ref": "mame:src/x.cpp inner", "lines": "4-6", "sha": sha}]}]}]}
pathlib.Path(sys.argv[2]).write_text(json.dumps(doc))
PY
RSREPORT=$T/restamp
out=$(python3 $H/restamp.py mame --pin mame0289 --new-ref pin1 --tree $T/newmame \
  --report-dir $RSREPORT 2>&1); check_case restamp/run $? 0 "1 moved" "$out"
print -r -- "$(cat $RSREPORT/*.md 2>/dev/null)" \
  | command grep -q 'moved `mame:src/x.cpp inner` lines `4-6` -> `5-7`' \
  && { print "PASS restamp/report"; ok=$((ok+1)); } || { print "FAIL restamp/report"; bad=$((bad+1)); }

# port_devices: a fake server in the shapes the real one answered, and a base whose entries overlap.
# 0x22C has a device only while `[sblaster]` of the conf it was started with keeps a card.
FAKE=$T/fake-server
cat > $FAKE <<'FAKEEND'
#!/usr/bin/env python3
import configparser, json, os, sys
mode, sb, booted = os.environ.get("FAKE_MODE", ""), True, False
for line in sys.stdin:
    m = json.loads(line)
    if "id" not in m:
        continue
    body = {"status": "ok"}
    if m["method"] == "tools/call":
        tool, a = m["params"]["name"], m["params"]["arguments"]
        if tool == "start":
            conf = configparser.ConfigParser()
            conf.read(a["conf"])
            sb, booted = conf.get("sblaster", "sbtype", fallback="sb16") != "none", False
        elif tool == "read_memory":
            booted = True
            body["hex"] = "".join("%02x07" % c for c in (b"    " if mode == "noprompt" else b"Z:\\>"))
        elif tool == "debug" and a["command"] == "EMU MACHINE":
            body["output"] = "Emulator machine:\nMachine: VGA S3 Trio"
        elif tool == "debug":
            port = int(a["command"].split()[1], 16)
            if mode == "dies":
                sys.exit("fake: the emulator is gone")
            bit = int(sb and port == 0x22C or port == 0x60 or (mode == "loud" and port == 0x5000)
                      or (booted and (port == 0x22B or mode == "late-loud" and port == 0x5000)))
            body["output"] = "DEBUG: PORTINFO %04X R1=%d R2=0 R4=0 W1=0 W2=0 W4=0" % (port, bit)
            if mode == "wrong-port" and port == 0x22C:
                body["output"] = body["output"].replace("022C", "022B")
            if mode == "garbled" and port == 0x22C:
                body["output"] = "DEBUG: PORTINFO usage: PORTINFO port (hex)"
    print(json.dumps({"jsonrpc": "2.0", "id": m["id"], "result": {"structuredContent": body}}),
          flush=True)
FAKEEND
chmod +x $FAKE
python3 - $T/ports.sqlite $T/empty.sqlite <<'PY'
import sqlite3, sys
for path, rows in zip(sys.argv[1:], ([(0x60, 0x60), (0x22C, 0x22C), (0x22B, 0x22C)], [])):
    con = sqlite3.connect(path)
    con.execute("CREATE TABLE entry (kind, served, lo, hi)")
    con.executemany("INSERT INTO entry VALUES ('port', 1, ?, ?)", rows)
    con.commit()
PY
sweep() { # base mode
  rm -f $T/sweep.tsv
  FAKE_MODE=$2 python3 $H/port_devices.py --server $FAKE --base $1 --only all --only no-sblaster \
    --out $T/sweep.tsv --raw $T/sweep.json 2>&1
}
out=$(sweep $T/ports.sqlite); check_case port_devices/swept $? 0 "probed=4" "$out"
out=$(cat $T/sweep.tsv 2>/dev/null)
check_case port_devices/per-config 0 0 "^0x022C	all	-$" "$out"
check_case port_devices/at-the-prompt 0 0 "^0x022B	-	all,no-sblaster$" "$out"
out=$(sweep $T/ports.sqlite late-loud); check_case port_devices/control-at-the-prompt $? 1 "control port" "$out"
out=$(sweep $T/ports.sqlite noprompt); check_case port_devices/no-prompt $? 3 "DOS prompt" "$out"
out=$(sweep $T/ports.sqlite wrong-port); check_case port_devices/wrong-port $? 3 "INVALID" "$out"
out=$(sweep $T/ports.sqlite dies); check_case port_devices/dead-server $? 3 "the emulator is gone" "$out"
out=$(cd $T && python3 $H/port_devices.py --server ./fake-server --base $T/ports.sqlite --only all \
  --out $T/rel.tsv --raw $T/rel.json 2>&1); check_case port_devices/relative-server $? 0 "answers in none" "$out"
out=$(python3 $H/port_devices.py --server $FAKE --base $T/ports.sqlite --only all \
  --out $T/nowhere/x.tsv --raw $T/rel.json 2>&1); check_case port_devices/unwritable $? 3 "INVALID" "$out"
out=$(sweep $T/ports.sqlite garbled); check_case port_devices/unread $? 3 "INVALID" "$out"
[ ! -e $T/sweep.tsv ] \
  && { print "PASS port_devices/unread-no-table"; ok=$((ok+1)); } || { print "FAIL port_devices/unread-no-table"; bad=$((bad+1)); }
out=$(sweep $T/empty.sqlite); check_case port_devices/no-ports $? 3 "nothing to probe" "$out"
out=$(sweep $T/ports.sqlite loud); check_case port_devices/control $? 1 "control port" "$out"

# rows.sh: the integrated tool answers over the real pinned sources.
# The real-tree cases read the checkouts beside the repository and the state root under
# XDG_STATE_HOME, which are the defaults lib.sh resolves with the knobs unset.
REAL=${H:h:h}
ST=${XDG_STATE_HOME:-$HOME/.local/state}/scry
out=$(KB_TREES=$REAL KB_SOURCES=$ST $H/rows.sh check --partial \
  $REAL/scry-dosbox-x/src/scry_dosbox_x/knowledge_rows/int13.json 2>&1)
check_case rows/check $? 0 "TOTAL" "$out"

# recheck: every finished slice's dictionary is checked.
S2=$T/state2; mkdir -p $S2/lanes/dx-real/dx-real-01; : > $S2/lanes/dx-real/dx-real-01/DONE
printf 'dx-real\tdx-real-01\tdx\tint13\t21\tdosbox-x\t%s\n' \
  $REAL/scry-dosbox-x/src/scry_dosbox_x/knowledge_rows > $S2/slices.tsv
out=$(KB_STATE=$S2 KB_TREES=$REAL KB_SOURCES=$ST python3 $H/recheck.py 2>&1)
check_case recheck/check $? 0 "rc 0" "$out"

# inventory: INVENTORY.md matches the dictionaries it was generated from.
out=$(KB_TREES=$REAL python3 $H/inventory.py 2>&1); check_case inventory/check $? 0 "up to date" "$out"

# base_state.py, unsealed.py, unsealed_parts.py: the real trees, read-only.
CORE=$REAL/scry-core
out=$(cd $CORE && KB_STATE=$S KB_TREES=$REAL KB_SOURCES=$ST UV_NO_SYNC=1 uv run python $H/base_state.py 2>&1)
check_case base_state/reads $? 0 "core:" "$out"
S3=$T/state3; mkdir -p $S3/lanes
out=$(cd $CORE && KB_STATE=$S3 KB_TREES=$REAL KB_SOURCES=$ST UV_NO_SYNC=1 uv run python $H/unsealed.py 2>&1)
check_case unsealed/lists $? 0 "list written" "$out"
out=$(cd $CORE && KB_STATE=$S3 KB_TREES=$REAL KB_SOURCES=$ST UV_NO_SYNC=1 uv run python $H/unsealed_parts.py dx 2>&1)
check_case unsealed_parts/lists $? 0 "dx list written" "$out"

print ""
print "smoke: $ok passed, $bad failed"
[ $bad -eq 0 ]
