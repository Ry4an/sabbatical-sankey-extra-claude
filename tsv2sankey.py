import argparse
import sys

parser = argparse.ArgumentParser()
parser.add_argument("--source", default="source")
parser.add_argument("--amount", default="dollars")
parser.add_argument("--dest", default="dest")
args = parser.parse_args()

header = sys.stdin.readline().strip().split("\t")
col = {name: i for i, name in enumerate(header)}

percent_mode = None

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    fields = line.split("\t")
    source = fields[col[args.source]]
    dest = fields[col[args.dest]]
    raw = fields[col[args.amount]]
    if percent_mode is None:
        percent_mode = raw.endswith("%")
    amount = raw.lstrip("$").rstrip("%")
    print(f"{source} [{amount}] {dest}")

if percent_mode is None:
    percent_mode = False

print("""
// === Settings ===

size w 600
 h 600
margin l 12
 r 12
 t 18
 b 20
bg color #ffffff
 transparent N
node w 12
 h 50
 spacing 75
 border 0
 theme a
 color #888888
 opacity 1
flow curvature 0.5
 inheritfrom outside-in
 color #999999
 opacity 0.45
layout order automatic
 justifyorigins N
 justifyends N
 reversegraph N
 attachincompletesto nearest
labels color #000000
 hide N
 highlight 0.75
 fontface sans-serif
 linespacing 0.2
 relativesize 110
 magnify 100
labelname appears Y
 size 16
 weight 400
labelvalue appears Y
 fullprecision Y
 position below
 weight 400
labelposition autoalign 0
 scheme auto
 first before
 breakpoint 4
value format ',.'
""",
" suffix '%'" if percent_mode else " prefix '$'",
"""
themeoffset a 6
 b 0
 c 0
 d 0
meta mentionsankeymatic N
 listimbalances Y
""")
