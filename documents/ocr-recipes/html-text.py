#!/usr/bin/env python3
"""Text capture of an HTML page: tags dropped, entities decoded, trailing blanks stripped.

usage: html-text.py <page.html> <capture.txt>
"""
import html
import re
import sys

raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
raw = re.sub(r"(?s)<!--.*?-->|<script.*?</script>|<style.*?</style>", "", raw)
raw = re.sub(r"(?i)<br\s*/?>|</p>|</tr>|</div>|</h\d>", "\n", raw)
raw = re.sub(r"<[^>]+>", "", raw)
text = html.unescape(raw).replace("\r\n", "\n").replace("\r", "\n")
text = "\n".join(line.rstrip() for line in text.split("\n"))
open(sys.argv[2], "w", encoding="utf-8").write(text if text.endswith("\n") else text + "\n")
