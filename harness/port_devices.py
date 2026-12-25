#!/usr/bin/env python3
"""port_devices.py: which ports of the base each DOSBox-X setting installs a device on.

It drives a DOSBox-X server over MCP stdio, headless, one session per configuration, and asks the
debugger's `PORTINFO` about every port a served entry covers, at the first prompt and again at the
DOS prompt. `--out` gets one line per port; `--raw` keeps every flag read.

`DOSBOX_X_BINARY` names the DOSBox-X, as it does for the server.

Exit: 0 swept; 1 the control port answered; 3 INVALID (an answer not read, or nothing probed).
"""
import argparse
import contextlib
import json
import os
import re
import signal
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
import kb_paths  # noqa: E402

from scry_kb_data import DB  # noqa: E402

#: A port no served entry covers: the proof that `PORTINFO` can answer no.
CONTROL = 0x5000
PORTINFO_LINE = re.compile(r"DEBUG: PORTINFO ([0-9A-F]{4}) R1=([01]) R2=([01]) R4=([01]) "
                           r"W1=([01]) W2=([01]) W4=([01])")
CALL_SECONDS = 120
BOOT_TRIES = 5

#: Every optional device installed. `tandy=on` adds the Tandy sound chip to a VGA machine. COM1 is
#: the server's input line in every session, so no conf decides it.
PRESENT = {
    "dosbox": {"machine": "svga_s3"},
    "sblaster": {"sbtype": "sb16", "oplmode": "auto"},
    "gus": {"gus": "true"},
    "midi": {"mpu401": "intelligent"},
    "joystick": {"joysticktype": "2axis"},
    "serial": {"serial2": "dummy"},
    "parallel": {"parallel1": "printer"},
    "ide, primary": {"enable": "true"},
    "ide, secondary": {"enable": "true"},
    "fdc, primary": {"enable": "true"},
    "speaker": {"tandy": "on"},
}
NO_SB = {"sblaster": {"sbtype": "none"}}
NO_OPL = {"sblaster": {"oplmode": "none"}}
NO_GUS = {"gus": {"gus": "false"}}
NO_MPU = {"midi": {"mpu401": "none"}}
NO_JOY = {"joystick": {"joysticktype": "none"}}
NO_SERIAL = {"serial": {f"serial{n}": "disabled" for n in range(2, 10)}}
NO_LPT = {"parallel": {"parallel1": "disabled"}}
NO_IDE = {"ide, primary": {"enable": "false"}, "ide, secondary": {"enable": "false"}}
NO_FDC = {"fdc, primary": {"enable": "false"}}
NO_TANDY = {"speaker": {"tandy": "off"}}
TANDY = {"dosbox": {"machine": "tandy"}}


def merged(*layers):
    out = {}
    for layer in layers:
        for section, keys in layer.items():
            out.setdefault(section, {}).update(keys)
    return out


CONFIGS = {
    "default": {},
    "all": PRESENT,
    "no-sblaster": merged(PRESENT, NO_SB),
    "no-adlib": merged(PRESENT, NO_OPL),
    "no-sblaster-opl3": merged(PRESENT, NO_SB, {"sblaster": {"oplmode": "opl3"}}),
    "sb1": merged(PRESENT, {"sblaster": {"sbtype": "sb1"}}),
    "opl2": merged(PRESENT, {"sblaster": {"oplmode": "opl2"}}),
    "no-gus": merged(PRESENT, NO_GUS),
    "no-mpu401": merged(PRESENT, NO_MPU),
    "no-gameport": merged(PRESENT, NO_JOY),
    "no-serial": merged(PRESENT, NO_SERIAL),
    "no-parallel": merged(PRESENT, NO_LPT),
    "no-ide": merged(PRESENT, NO_IDE),
    "no-fdc": merged(PRESENT, NO_FDC),
    "no-disk": merged(PRESENT, NO_IDE, NO_FDC),
    "no-tandysound": merged(PRESENT, NO_TANDY),
    "none": merged(PRESENT, NO_SB, NO_OPL, NO_GUS, NO_MPU, NO_JOY, NO_SERIAL, NO_LPT, NO_IDE,
                   NO_FDC, NO_TANDY),
    "tandy": TANDY,
    "tandy-all": merged(PRESENT, TANDY),
    "tandy-no-tandysound": merged(TANDY, NO_TANDY),
}


class Invalid(Exception):
    pass


def conf_text(settings):
    lines = []
    for section, keys in merged({"dosbox": {}}, settings).items():
        lines.append(f"[{section}]")
        lines += [f"{key}={value}" for key, value in keys.items()]
    return "\n".join(lines) + "\n"


def served_ports(base):
    """Every port any served `port` entry covers, each once."""
    con = sqlite3.connect(f"file:{base}?mode=ro", uri=True)
    try:
        rows = con.execute("SELECT lo, hi FROM entry WHERE kind='port' AND served=1").fetchall()
    finally:
        con.close()
    return sorted({port for lo, hi in rows for port in range(lo, hi + 1)})


class Server:
    """A newline-delimited MCP stdio client, enough to call tools."""

    def __init__(self, command, cwd, env, errors):
        self.sent = 0
        self.process = subprocess.Popen([command], cwd=cwd, env=env, stdin=subprocess.PIPE,
                                        stdout=subprocess.PIPE, stderr=errors, text=True)

    def initialize(self):
        self.send("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                 "clientInfo": {"name": "port-devices", "version": "0"}})
        self.send("notifications/initialized", {}, answered=False)

    def send(self, method, params, answered=True):
        message = {"jsonrpc": "2.0", "method": method, "params": params}
        if answered:
            self.sent += 1
            message["id"] = self.sent
        self.process.stdin.write(json.dumps(message) + "\n")
        self.process.stdin.flush()
        if not answered:
            return None
        signal.alarm(CALL_SECONDS)
        try:
            while line := self.process.stdout.readline():
                reply = json.loads(line)
                if reply.get("id") == self.sent and "method" not in reply:
                    return reply
        finally:
            signal.alarm(0)
        raise Invalid(f"the server ended before answering {method}")

    def call(self, tool, **arguments):
        reply = self.send("tools/call", {"name": tool, "arguments": arguments})
        body = reply.get("result", {}).get("structuredContent")
        if not isinstance(body, dict) or body.get("status") != "ok":
            raise Invalid(f"{tool} {arguments}: {json.dumps(body or reply)[:400]}")
        return body

    def stop(self):
        with contextlib.suppress(BrokenPipeError):
            self.process.stdin.close()
        try:
            self.process.wait(timeout=30)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()


def debug(server, command):
    body = server.call("debug", command=command)
    if body.get("clipped") or "note" in body:
        raise Invalid(f"`{command}` answered {body.get('output')!r}")
    return body["output"]


def portinfo(server, port):
    """The six flags of one port: r1 r2 r4 w1 w2 w4."""
    command = f"PORTINFO {port:X}"
    output = debug(server, command)
    found = PORTINFO_LINE.fullmatch(output.strip())
    if found is None or int(found[1], 16) != port:
        raise Invalid(f"`{command}` answered {output!r}, not its line for that port")
    return "".join(found.groups()[1:])


def reach_prompt(server):
    for _ in range(BOOT_TRIES):
        server.call("run_for", milliseconds=2000, seconds=60)
        # `screen_view` decodes no Tandy text mode; every text mode here keeps its buffer at B800.
        cells = b"".join(bytes.fromhex(server.call("read_memory", ref=f"B800:{at:04X}",
                                                   length=128)["hex"])
                         for at in range(0, 1024, 128))
        if b"Z:\\>" in cells[::2]:
            return
    raise Invalid("the guest never showed the DOS prompt")


def sweep_one(command, env, name, ports):
    with tempfile.TemporaryDirectory(prefix="port-devices-") as work:
        conf = Path(work) / f"{name}.conf"
        conf.write_text(conf_text(CONFIGS[name]), encoding="ascii")
        said = Path(work) / "server.err"
        with open(said, "w", encoding="utf-8") as errors:
            server = Server(command, work, env, errors)
            try:
                server.initialize()
                server.call("start", conf=str(conf), cwd=work, shared=False, session_seconds=600)
                machine = debug(server, "EMU MACHINE").splitlines()[-1]
                first = {p: portinfo(server, p) for p in ports}
                reach_prompt(server)
                booted = {p: portinfo(server, p) for p in ports}
                server.call("close")
            except (Invalid, OSError) as error:
                # Read before the directory goes; a server still up closes its emulator on EOF.
                last = said.read_text(encoding="utf-8", errors="replace").strip()[-2000:]
                raise Invalid(f"{name}: {error}\n{last}") from error
            finally:
                server.stop()
    return {"machine": machine, "first": first, "booted": booted}


def answers(flags):
    return "1" in flags


def moved(sweep, port):
    return sweep["first"][port] != sweep["booted"][port]


def table(ports, swept):
    lines = ["port\tanswers_in\tdiffers_at_dos_prompt_in"]
    for p in ports:
        there = [n for n, s in swept.items() if answers(s["first"][p])]
        later = [n for n, s in swept.items() if moved(s, p)]
        lines.append(f"0x{p:04X}\t{','.join(there) or '-'}\t{','.join(later) or '-'}")
    return "\n".join(lines) + "\n"


def timed_out(_signal, _frame):
    raise Invalid(f"no answer from the server in {CALL_SECONDS}s")


def main():
    args = argparse.ArgumentParser(description=__doc__,
                                   formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument("--server", default=str(kb_paths.DX_TREE / ".venv/bin/scry-dosbox-x"),
                      help="the DOSBox-X MCP server command (default: the checkout's)")
    args.add_argument("--base", default=str(DB), help="the published base (default: the package's)")
    args.add_argument("--only", action="append", choices=list(CONFIGS), metavar="CONFIG",
                      help="a configuration to sweep; repeatable (default: all of them)")
    args.add_argument("--out", required=True, help="the table, one line per port")
    args.add_argument("--raw", required=True, help="every flag read, as JSON")
    opts = args.parse_args()
    signal.signal(signal.SIGALRM, timed_out)
    # Each session starts the server in its own directory, where a relative path names nothing.
    command = os.path.abspath(opts.server)
    try:
        covered = served_ports(opts.base)
        if not covered:
            raise Invalid(f"no served port entry in {opts.base}: nothing to probe")
        ports = sorted([*covered, CONTROL])
        swept = {}
        for name in opts.only or CONFIGS:
            swept[name] = sweep_one(command, os.environ, name, ports)
            there = sum(answers(f) for f in swept[name]["first"].values())
            later = sum(moved(swept[name], p) for p in ports)
            print(f"{name}\t{swept[name]['machine']}\tprobed={len(ports)}\tanswer={there}"
                  f"\tdiffer_at_dos_prompt={later}", flush=True)
        Path(opts.raw).write_text(json.dumps(swept), encoding="ascii")
        Path(opts.out).write_text(table(ports, swept), encoding="ascii")
    except (Invalid, OSError, sqlite3.Error, ValueError, LookupError, TypeError) as error:
        print(f"INVALID: {error}", file=sys.stderr)
        return 3
    loud = [n for n, s in swept.items()
            if answers(s["first"][CONTROL]) or answers(s["booted"][CONTROL])]
    if loud:
        print(f"FAIL: the control port 0x{CONTROL:X} answers in {', '.join(loud)}", file=sys.stderr)
        return 1
    print(f"swept {len(ports)} ports in {len(swept)} configurations; control 0x{CONTROL:X} "
          "answers in none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
