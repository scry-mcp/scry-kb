"""restamp.py, seen red first: a made-up moved line must be reported as moved, a line whose text
changed as changed, and a line that did not move not at all. The fixtures are trees and
dictionaries of their own, so no real pin is read.

Where the repository's `addopts` applies, run this with `--no-cov`: its floor is the whole
package's, and a partial run is red by construction (pyproject.toml says so beside `addopts`).
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from scry_core.knowledge.quote import stamp

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "restamp.py"

OLD = """int outer(void) {
  return 1;
}
/* the line a row cites */
int inner(int x) {
  return x + 1;
}
"""

_DIGESTS: dict[tuple[str, str], str] = {}


def digest_of_source(ref: str, lines: str) -> str:
    """The digest of `lines` as the old tree holds them: what the quote carries as its `sha`."""
    return _DIGESTS[(ref, lines)]


def make_dictionary(root: Path, quotes: list[tuple[str, str]], scheme: str,
                    sub: str = "") -> Path:
    """A dictionary whose one entry carries one row per quote, in a tree at `root`."""
    folder = root / "src" / "scry_core" / "knowledge_rows" / sub
    folder.mkdir(parents=True, exist_ok=True)
    rows = [{"n": str(n), "on": "is", "of": scheme, "text": "a row the test made",
             "quotes": [{"ref": ref, "lines": lines, "sha": digest_of_source(ref, lines)}]}
            for n, (ref, lines) in enumerate(quotes, start=1)]
    doc = {"format": "scry-knowledge/2", "dictionary": "d", "title": "t", "kind": "call",
           "scope": "test", "covers": "a test", "source": "emulator",
           "entries": [{"key": "0x21", "name": "a call", "rows": rows}]}
    path = folder / "d.json"
    path.write_text(json.dumps(doc), encoding="utf-8")
    return path


def env_of(tmp_path: Path) -> dict[str, str]:
    return {"KB_STATE": str(tmp_path / "state"), "KB_SOURCES": str(tmp_path / "sources"),
            "KB_TREES": str(tmp_path / "trees"), "PATH": "/usr/bin:/bin:/usr/local/bin"}


def run(tmp_path: Path, quotes: list[tuple[str, str]], old: str, new: str,
        scheme: str = "mame", sub: str = "", pin: str = "mame0289"
        ) -> subprocess.CompletedProcess[str]:
    """A mame move: the old tree under KB_SOURCES, the new one passed to `--tree`. The pin is
    the tag the materialised tree is named for."""
    old_root = tmp_path / "sources" / "sources" / "mame-mame0289"
    old_root.mkdir(parents=True, exist_ok=True)
    (old_root / "src").mkdir(parents=True, exist_ok=True)
    (old_root / "src" / "x.cpp").write_text(old, encoding="utf-8")
    new_tree = tmp_path / "newmame"
    (new_tree / "src").mkdir(parents=True, exist_ok=True)
    (new_tree / "src" / "x.cpp").write_text(new, encoding="utf-8")
    _DIGESTS.clear()
    for ref, lines in quotes:
        first, last = (int(n) for n in (lines.split("-") + [lines.split("-")[0]])[:2])
        _DIGESTS[(ref, lines)] = stamp(old.splitlines()[first - 1:last])
    make_dictionary(tmp_path / "trees" / "scry-core-knowledge", quotes, scheme, sub)
    return subprocess.run(
        [sys.executable, str(SCRIPT), scheme, "--pin", pin, "--new-ref", "pin1",
         "--tree", str(new_tree), "--report-dir", str(tmp_path / "report")],
        capture_output=True, text=True, env=env_of(tmp_path), timeout=120)


def report_text(tmp_path: Path) -> str:
    held = sorted((tmp_path / "report").glob("*.md"))
    assert held, "the run wrote no report"
    return held[0].read_text(encoding="utf-8")


def test_moved_line_is_reported(tmp_path: Path) -> None:
    # The cited lines 4-6 move down one when a line is inserted above them: same text, new place.
    new = OLD.replace("int outer(void) {", "int outer(void) {\n  int added;", 1)
    done = run(tmp_path, [("mame:src/x.cpp inner", "4-6")], OLD, new)
    assert done.returncode == 0, done.stdout + done.stderr
    held = report_text(tmp_path)
    assert "moved `mame:src/x.cpp inner` lines `4-6` -> `5-7`" in held
    assert "0 unchanged, 1 moved, 0 changed" in held


def test_changed_line_is_reported(tmp_path: Path) -> None:
    # The cited text itself is rewritten: the row has to be read again, and both texts are shown.
    new = OLD.replace("return x + 1;", "return x - 1;")
    done = run(tmp_path, [("mame:src/x.cpp inner", "4-6")], OLD, new)
    assert done.returncode == 0, done.stdout + done.stderr
    held = report_text(tmp_path)
    assert "changed `mame:src/x.cpp inner` lines `4-6`" in held
    assert "return x + 1;" in held and "return x - 1;" in held
    assert "0 unchanged, 0 moved, 1 changed" in held


def test_a_deleted_line_inside_the_quote_shows_only_the_span(tmp_path: Path) -> None:
    # A line removed inside the cited span is a change; the report shows the span, not the file.
    old = "ctx1\nctx2\nA\nB\nC\nctx3\nctx4\n"
    new = "ctx1\nctx2\nA\nC\nctx3\nctx4\n"
    done = run(tmp_path, [("mame:src/x.cpp inner", "3-5")], old, new)
    assert done.returncode == 0, done.stdout + done.stderr
    held = report_text(tmp_path)
    assert "changed `mame:src/x.cpp inner` lines `3-5`" in held
    assert "ctx1" not in held and "ctx4" not in held


def test_unchanged_is_not_listed(tmp_path: Path) -> None:
    done = run(tmp_path, [("mame:src/x.cpp inner", "4-6")], OLD, OLD)
    assert done.returncode == 0, done.stdout + done.stderr
    held = report_text(tmp_path)
    assert "1 unchanged, 0 moved, 0 changed" in held
    assert "moved `" not in held and "changed `" not in held


def test_a_nested_dictionary_is_examined(tmp_path: Path) -> None:
    """The shared chips sit under `knowledge_rows/chips/`: a flat search skipped them silently."""
    done = run(tmp_path, [("mame:src/x.cpp inner", "4-6")], OLD, OLD, sub="chips")
    assert done.returncode == 0, done.stdout + done.stderr
    assert "1 unchanged, 0 moved, 0 changed" in report_text(tmp_path)


def test_nothing_examined_is_invalid(tmp_path: Path) -> None:
    done = run(tmp_path, [("mame:src/x.cpp inner", "4-6")], OLD, OLD, scheme="dosbox-x")
    assert done.returncode == 3, done.stdout + done.stderr
    assert "INVALID" in done.stderr


def test_the_pin_reported_is_the_tag_the_old_tree_holds(tmp_path: Path) -> None:
    done = run(tmp_path, [("mame:src/x.cpp inner", "4-6")], OLD, OLD)
    assert done.returncode == 0, done.stdout + done.stderr
    assert "- pin: `mame0289`" in report_text(tmp_path)


def test_mame_refuses_a_pin_the_old_tree_does_not_hold(tmp_path: Path) -> None:
    """The MAME tree is one tag, named for it: a `--pin` naming another is not read, so it is
    refused rather than printed."""
    done = run(tmp_path, [("mame:src/x.cpp inner", "4-6")], OLD, OLD, pin="pin0")
    assert done.returncode == 3, done.stdout + done.stderr
    assert "INVALID" in done.stderr and "pin0" in done.stderr
    assert not sorted((tmp_path / "report").glob("*.md"))


def test_a_citation_missing_at_the_new_ref_keeps_the_rest_of_the_report(tmp_path: Path) -> None:
    """One unreadable citation is named and the others are still classified."""
    old_root = tmp_path / "sources" / "sources" / "mame-mame0289"
    (old_root / "src").mkdir(parents=True)
    (old_root / "src" / "x.cpp").write_text(OLD, encoding="utf-8")
    (old_root / "src" / "y.cpp").write_text(OLD, encoding="utf-8")
    new = OLD.replace("int outer(void) {", "int outer(void) {\n  int added;", 1)
    new_tree = tmp_path / "newmame"
    (new_tree / "src").mkdir(parents=True)
    (new_tree / "src" / "y.cpp").write_text(new, encoding="utf-8")
    quotes = [("mame:src/x.cpp inner", "4-6"), ("mame:src/y.cpp inner", "4-6")]
    _DIGESTS.clear()
    for ref, lines in quotes:
        _DIGESTS[(ref, lines)] = stamp(OLD.splitlines()[3:6])
    make_dictionary(tmp_path / "trees" / "scry-core-knowledge", quotes, "mame")
    done = subprocess.run(
        [sys.executable, str(SCRIPT), "mame", "--pin", "mame0289", "--new-ref", "pin1",
         "--tree", str(new_tree), "--report-dir", str(tmp_path / "report")],
        capture_output=True, text=True, env=env_of(tmp_path), timeout=120)
    assert done.returncode == 1, done.stdout + done.stderr
    held = report_text(tmp_path)
    assert "src/x.cpp" in held and "unreadable" in held
    assert "moved `mame:src/y.cpp inner` lines `4-6` -> `5-7`" in held


def test_dosbox_x_reads_both_refs_from_the_checkout(tmp_path: Path) -> None:
    repo = tmp_path / "checkout"
    (repo / "src").mkdir(parents=True)
    (repo / "src" / "x.cpp").write_text(OLD, encoding="utf-8")
    subprocess.run(["git", "-C", str(repo), "init", "-q"], check=True, capture_output=True)
    git = ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.test"]

    def commit(message: str) -> str:
        subprocess.run([*git, "add", "-A"], check=True, capture_output=True)
        subprocess.run([*git, "commit", "-qm", message], check=True, capture_output=True)
        return subprocess.run([*git, "rev-parse", "HEAD"], check=True, text=True,
                              capture_output=True).stdout.strip()

    first = commit("old")
    (repo / "src" / "x.cpp").write_text(
        OLD.replace("int outer(void) {", "int outer(void) {\n  int added;", 1), encoding="utf-8")
    second = commit("new")
    _DIGESTS.clear()
    _DIGESTS[("dosbox-x:src/x.cpp inner", "4-6")] = stamp(OLD.splitlines()[3:6])
    make_dictionary(tmp_path / "trees" / "scry-core-knowledge",
                    [("dosbox-x:src/x.cpp inner", "4-6")], "dosbox-x")
    done = subprocess.run(
        [sys.executable, str(SCRIPT), "dosbox-x", "--pin", first, "--new-ref", second,
         "--tree", str(repo), "--report-dir", str(tmp_path / "report")],
        capture_output=True, text=True, env=env_of(tmp_path), timeout=120)
    assert done.returncode == 0, done.stdout + done.stderr
    assert "moved `dosbox-x:src/x.cpp inner` lines `4-6` -> `5-7`" in report_text(tmp_path)


def test_digest_agrees_with_the_package() -> None:
    """restamp folds white space as `quote.stamp` does, or every quote would read as changed."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("restamp_under_test", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules["restamp_under_test"] = module
    spec.loader.exec_module(module)
    for block in (["a  b\tc", "  d "], ["a", "", "b"], ["a", "   ", "b"]):
        assert module.stamp(block) == stamp(block), block
