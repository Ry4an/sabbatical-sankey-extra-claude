import argparse
import sys
import urllib.request
import plotly.graph_objects as go

parser = argparse.ArgumentParser()
parser.add_argument("--source", default="source")
parser.add_argument("--amount", default="dollars")
parser.add_argument("--dest", default="dest")
parser.add_argument("--output", default="sankey.png")
parser.add_argument("--url")
args = parser.parse_args()

if args.url:
    response = urllib.request.urlopen(args.url)
    lines = iter(response.read().decode("utf-8").splitlines())
else:
    lines = iter(sys.stdin)

header = next(lines).strip().split("\t")
col = {name: i for i, name in enumerate(header)}

flows = []
for line in lines:
    line = line.strip()
    if not line:
        continue
    fields = line.split("\t")
    source = fields[col[args.source]]
    dest = fields[col[args.dest]]
    raw = fields[col[args.amount]]
    amount = float(raw.lstrip("$").rstrip("%").replace(",", ""))
    flows.append((source, dest, amount))

labels = list(dict.fromkeys(n for src, dst, _ in flows for n in (src, dst)))
idx = {name: i for i, name in enumerate(labels)}

fig = go.Figure(go.Sankey(
    node=dict(label=labels, pad=15, thickness=20),
    link=dict(
        source=[idx[src] for src, _, __ in flows],
        target=[idx[dst] for _, dst, __ in flows],
        value=[amt for _, __, amt in flows],
    ),
))
fig.write_image(args.output, width=900, height=600)
print(args.output)
