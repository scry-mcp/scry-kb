#!/usr/bin/env python3
"""restamp.py: what a move of the emulator's pin does to the lines the base cites.

A quote is a `ref` (`<scheme>:<file> <symbol>`), a span of `lines` and the digest of their text.
The text is what a row's evidence is; the line numbers are only where it sits today. So a pin
move leaves three outcomes for a cited span, and the report names each:

- `unchanged`: the same text at the same lines.
- `moved`: the same text, at other lines. The digest still holds, so only the `lines` are
  rewritten: no reader and no reopen.
- `changed`: the text at the cited place is no longer what the row cites. The row reopens and a
  person reads it again.

The old pin is read at its own tree (MAME's materialised tree, named for the tag it holds, or the
checkout's `git show`), the new ref at `--tree`. It writes nothing but its report directory.
"""
from __future__ import annotations

import argparse
import datetime
import difflib
import hashlib
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

import kb_paths

EMULATORS = ("dosbox-x", "mame")
_SHOWN = 20
_SPAN = re.compile(r"([1-9][0-9]*)(?:-([1-9][0-9]*))?")


class Invalid(Exception):
    """A source, a dictionary or a run that could not give what a report needs: exit 3."""


def fold(line: str) -> str:
    """A line with every run of white space folded to one space, as the digest reads it."""
    return " ".join(line.split())


def stamp(lines: list[str]) -> str:
    """The digest of `lines`: their text with runs of white space folded.

    The fold runs over the joined block, not line by line: a blank line inside a quote then
    collapses with the spaces around it, as `quote.stamp` does.
    """
    return hashlib.sha256(" ".join(" ".join(lines).split()).encode("utf-8")).hexdigest()


def span(text: str) -> tuple[int, int]:
    found = _SPAN.fullmatch(text) if isinstance(text, str) else None
    if not found:
        raise Invalid(f"`lines` is `a-b` or `a`, from line 1; got {text!r}")
    first = int(found.group(1))
    last = int(found.group(2) or first)
    if last < first:
        raise Invalid(f"`lines` runs downward: {text!r}")
    return first, last


def split_file(text: str) -> list[str]:
    held = text.replace("\r\n", "\n").split("\n")
    return held[:-1] if held and held[-1] == "" else held


class Reader:
    """The lines of a ref's file at one commit or tag."""

    def __init__(self, emulator: str, tree: Path, ref: str) -> None:
        self.emulator, self.tree, self.ref = emulator, tree, ref
        self._held: dict[str, list[str]] = {}

    def lines(self, file: str) -> list[str]:
        if file in self._held:
            return self._held[file]
        if self.emulator == "mame":
            path = self.tree / file
            if not path.is_file():
                raise Invalid(f"{path} is not a file: the MAME tree holds the files of the "
                              "pinned tag at their own paths")
            text = path.read_bytes().decode("utf-8", errors="replace")
        else:
            done = subprocess.run(["git", "-C", str(self.tree), "show", f"{self.ref}:{file}"],
                                  capture_output=True, check=False)
            if done.returncode != 0:
                raise Invalid(f"git show {self.ref}:{file} failed in {self.tree}: "
                              f"{done.stderr.decode(errors='replace').strip()}")
            text = done.stdout.decode("utf-8", errors="replace")
        self._held[file] = split_file(text)
        return self._held[file]


@dataclass
class Cited:
    """One row quote that names the emulator."""

    dictionary: str
    entry: str
    row: str
    subject: str
    text: str
    ref: str
    lines: str
    sha: str

    @property
    def file(self) -> str:
        return self.ref.partition(":")[2].split(" ", 1)[0]


@dataclass
class Finding:
    cited: Cited
    kind: str  # moved | changed
    new_lines: str = ""
    old_text: list[str] = field(default_factory=list)
    new_text: list[str] = field(default_factory=list)
    note: str = ""


def entry_id(doc: dict, entry: dict) -> str:
    scope, kind, key = doc.get("scope"), doc.get("kind"), entry.get("key")
    if scope is None or kind is None or key is None:
        return str(key)
    access = entry.get("access") or ""
    return f"{scope}:{kind}:{key}" + (f":{access}" if access else "")


def dictionaries() -> list[tuple[str, Path]]:
    """Each dictionary a tree declares, as the tree's own label and its path.

    A dictionary sits flat or under a folder of its own kind (`knowledge_rows/chips/`), so the
    search recurses: a flat glob skipped the shared chips without saying so.
    """
    out = []
    for prefix, (root, _parts) in sorted(kb_paths.TREES_BY_PREFIX.items()):
        folder = Path(root) / "knowledge_rows"
        if folder.is_dir():
            out.extend((f"{prefix}/{path.relative_to(root)}", path)
                       for path in sorted(folder.rglob("*.json")))
    return out


def cited_in(label: str, path: Path, scheme: str) -> list[Cited]:
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as bad:
        raise Invalid(f"{path} could not be read: {bad}") from bad
    out = []
    for entry in doc.get("entries") or []:
        eid = entry_id(doc, entry)
        for row in entry.get("rows") or []:
            for quote in row.get("quotes") or []:
                ref = str(quote.get("ref") or "")
                if ref.partition(":")[0] != scheme:
                    continue
                out.append(Cited(label, eid, str(row.get("n") or ""), str(row.get("on") or ""),
                                 str(row.get("text") or ""), ref, str(quote.get("lines") or ""),
                                 str(quote.get("sha") or "")))
    return out


def classify(old: list[str], new: list[str], cited: Cited) -> tuple[Finding | None, str, str]:
    """(the finding, the outcome, the fault). A fault names a citation the base itself owes."""
    where = f"{cited.dictionary} {cited.entry} row {cited.row} `{cited.ref}`"
    try:
        first, last = span(cited.lines)
    except Invalid as bad:
        return None, "", f"{where}: {bad}"
    if last > len(old):
        return None, "", (f"{where}: lines {cited.lines} are outside the old file, which has "
                          f"{len(old)} lines")
    if not cited.sha:
        return None, "", f"{where}: no digest: `rows quote --stamp` writes it"
    held = old[first - 1:last]
    if stamp(held) != cited.sha:
        return None, "", (f"{where}: the old pin does not give its digest, so the base is stale "
                          "before the move")
    if last <= len(new) and stamp(new[first - 1:last]) == cited.sha:
        return None, "unchanged", ""
    matcher = difflib.SequenceMatcher(a=[fold(line) for line in old],
                                      b=[fold(line) for line in new], autojunk=False)
    overlapping = [op for op in matcher.get_opcodes() if op[1] < last and op[2] > first - 1]
    if overlapping and all(op[0] == "equal" for op in overlapping):
        start = overlapping[0][3] + (first - 1 - overlapping[0][1])
        end = start + (last - first + 1)
        if end <= len(new) and stamp(new[start:end]) == cited.sha:
            new_span = f"{start + 1}-{end}" if end > start + 1 else str(start + 1)
            return Finding(cited, "moved", new_span), "moved", ""
    # The new text is what stands where the span stood: an `equal` run counts only the part of
    # it the span covers, or a run that merely touches the span drags its whole tail in.
    starts: list[int] = []
    ends: list[int] = []
    for tag, i1, i2, j1, j2 in overlapping:
        if tag == "equal":
            low = max(i1, first - 1)
            high = min(i2, last)
            starts.append(j1 + (low - i1))
            ends.append(j1 + (high - i1))
        else:
            starts.append(j1)
            ends.append(j2)
    start = min(starts) if starts else min(first - 1, len(new))
    end = max(ends) if ends else start
    note = "" if overlapping else "the old file has no lines there any more"
    return Finding(cited, "changed", old_text=held, new_text=new[start:end],
                   note=note), "changed", ""


def shown(lines: list[str]) -> list[str]:
    if len(lines) <= _SHOWN:
        return lines
    return [*lines[:_SHOWN], f"... {len(lines) - _SHOWN} more lines"]


def group(findings: list[Finding], key: str) -> dict[str, list[Finding]]:
    out: dict[str, list[Finding]] = {}
    for finding in findings:
        out.setdefault(getattr(finding.cited, key), []).append(finding)
    return out


def render(got: argparse.Namespace, findings: list[Finding], faults: list[str],
           counts: dict[str, int], examined: int, files: int) -> str:
    changed = sum(1 for f in findings if f.kind == "changed")
    moved = len(findings) - changed
    reopen = sorted({f.cited.dictionary for f in findings if f.kind == "changed"})
    rows = {(f.cited.dictionary, f.cited.entry, f.cited.row) for f in findings
            if f.kind == "changed"}
    out = [
        f"# Restamp {got.emulator}: {got.pin[:9]} -> {got.new_ref[:9]}",
        "",
        f"- date: {datetime.date.today().isoformat()}",
        f"- pin: `{got.pin}`",
        f"- new ref: `{got.new_ref}`",
        f"- tree: `{got.tree}`",
        f"- files: {files}",
        f"- quotes: {examined} examined; {counts.get('unchanged', 0)} unchanged, {moved} moved, "
        f"{changed} changed",
        f"- reopen: {len(reopen)} dictionaries, {len(rows)} rows need a reader",
        f"- faults: {len(faults)}",
        "",
        "A moved line keeps its digest: rewrite its `lines` and no reader is needed. A changed "
        "line reopens its part and a person reads the row again.",
        "",
        "## Which need a person",
        "",
        "| dictionary | moved | changed |",
        "|---|---|---|",
    ]
    by_dictionary = group(findings, "dictionary")
    for label in sorted(by_dictionary):
        mine = by_dictionary[label]
        out.append(f"| {label} | {sum(1 for f in mine if f.kind == 'moved')} | "
                   f"{sum(1 for f in mine if f.kind == 'changed')} |")
    for label in sorted(by_dictionary):
        out += ["", f"## {label}", ""]
        by_entry = group(by_dictionary[label], "entry")
        for entry in sorted(by_entry):
            rows_of = group(by_entry[entry], "row")
            for row in sorted(rows_of, key=lambda n: (len(n), n)):
                first = rows_of[row][0].cited
                out += [f"### {entry} row {row} ({first.subject}): {first.text}", ""]
                for finding in rows_of[row]:
                    cited = finding.cited
                    if finding.kind == "moved":
                        out.append(f"- moved `{cited.ref}` lines `{cited.lines}` -> "
                                   f"`{finding.new_lines}`")
                        continue
                    out.append(f"- changed `{cited.ref}` lines `{cited.lines}`")
                    if finding.note:
                        out.append(f"  {finding.note}")
                    out += ["  old:", "  ```",
                            *[f"  {line}" for line in shown(finding.old_text)], "  ```"]
                    if finding.new_text:
                        out += ["  new:", "  ```",
                                *[f"  {line}" for line in shown(finding.new_text)], "  ```"]
                    else:
                        out.append("  new: no lines stand in its place any more.")
                out.append("")
    if faults:
        out += ["## Faults", "", *[f"- {fault}" for fault in faults], ""]
    return "\n".join(out).rstrip() + "\n"


def tag_of_tree(tree: Path, pin: str) -> str:
    """The tag a materialised MAME tree holds, checked against `pin`: the tree is extracted as
    `mame-<tag>`, so the pin a report prints is the one the old side was actually read at."""
    tag = tree.name.removeprefix("mame-")
    if tag == tree.name or pin != tag:
        raise Invalid(f"--pin {pin!r} is not the tag of the old tree {tree} "
                      f"({tag!r}): MAME's tree holds one tag, and restamp reads that")
    return tag


def run(got: argparse.Namespace) -> int:
    if got.emulator == "mame":
        got.pin = tag_of_tree(Path(kb_paths.MAME_SRC), got.pin)
    old_tree = Path(kb_paths.MAME_SRC) if got.emulator == "mame" else got.tree
    old = Reader(got.emulator, old_tree, got.pin)
    new = Reader(got.emulator, got.tree, got.new_ref)
    by_file: dict[str, list[Cited]] = {}
    examined = 0
    for label, path in dictionaries():
        for cited in cited_in(label, path, got.emulator):
            by_file.setdefault(cited.file, []).append(cited)
            examined += 1
    if not examined:
        raise Invalid(f"no dictionary cites {got.emulator}: nothing was examined")
    counts: dict[str, int] = {}
    findings: list[Finding] = []
    faults: list[str] = []
    files = 0
    for file in sorted(by_file):
        try:
            held, other = old.lines(file), new.lines(file)
        except Invalid as bad:
            faults += [f"{cited.dictionary} {cited.entry} row {cited.row} `{cited.ref}`: "
                       f"unreadable, so not classified: {bad}" for cited in by_file[file]]
            continue
        files += 1
        for cited in by_file[file]:
            finding, outcome, fault = classify(held, other, cited)
            if fault:
                faults.append(fault)
                continue
            counts[outcome] = counts.get(outcome, 0) + 1
            if finding is not None:
                findings.append(finding)
    if not files:
        raise Invalid(f"no cited file could be read at either ref: nothing was examined "
                      f"({len(faults)} unreadable)")
    report_dir = Path(got.report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)
    target = report_dir / f"{got.emulator}-{got.pin[:7]}-to-{got.new_ref[:7]}.md"
    target.write_text(render(got, findings, faults, counts, examined, files), encoding="utf-8")
    changed = sum(1 for f in findings if f.kind == "changed")
    print(f"restamp {got.emulator} {got.pin[:9]} -> {got.new_ref[:9]}: {examined} quotes over "
          f"{files} files, {counts.get('unchanged', 0)} unchanged, {len(findings) - changed} "
          f"moved, {changed} changed, {len(faults)} faults; report {target}")
    return 1 if faults else 0


def main(argv: list[str] | None = None) -> int:
    ask = argparse.ArgumentParser(
        prog="restamp", description="List the cited lines a move of the emulator's pin leaves "
        "unchanged, moves or changes, grouped by dictionary and row.",
        epilog="Exit 0 the report is written, 1 the report holds a fault of the base, 2 a bad "
               "option, 3 INVALID (no dictionary cites the emulator, or a source or a "
               "dictionary could not be read).")
    ask.add_argument("emulator", choices=EMULATORS)
    ask.add_argument("--pin", required=True, help="the commit or tag the base is read at today")
    ask.add_argument("--new-ref", required=True, help="the commit or tag the pin moves to")
    ask.add_argument("--tree", type=Path, required=True,
                     help="the emulator's tree at the new ref: MAME's files of the tag, or a "
                          "DOSBox-X checkout that holds both refs")
    ask.add_argument("--report-dir", type=Path,
                     default=kb_paths.STATE / "restamp", help="where the report is written")
    got = ask.parse_args(argv)
    try:
        return run(got)
    except (Invalid, OSError, ValueError) as bad:
        print(f"INVALID: {bad}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
