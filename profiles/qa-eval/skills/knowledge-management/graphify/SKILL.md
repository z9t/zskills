---
name: graphify
description: Build a knowledge graph from any folder — code, docs, papers, images. Outputs interactive HTML, Obsidian vault, and GraphRAG JSON. Trigger slash-graphify
---

# /graphify — Hermes Skill

Build a persistent knowledge graph from any folder of files. Uses parallel subagents for semantic extraction, networkx for clustering, and outputs an interactive HTML visualization + Obsidian vault + JSON graph.

## Quick Start

```
/graphify <path>                    # run on specific folder
/graphify <path> --mode deep         # aggressive INFERRED edge extraction
/graphify <path> --update            # re-extract only changed files
/graphify query "<question>"        # BFS traversal query
/graphify path "ConceptA" "ConceptB" # shortest path
/graphify explain "<node>"          # plain-language explanation
```

## Prerequisites

- graphifyy installed (done)
- delegate_task tool for parallel subagent extraction

## Step 1 — Detect files

```python
python3 -c "
import json
from graphify.detect import detect
from pathlib import Path
result = detect(Path('INPUT_PATH'))
print(json.dumps(result))
" > .graphify_detect.json
```

Present clean summary. If total_files is 0 — stop. If total_words > 2M or total_files > 200 — warn + show top 5 subdirs.

## Step 2 — Structural extraction (code, free)

```python
python3 -c "
import json
from graphify.extract import collect_files, extract
from pathlib import Path

detect = json.loads(Path('.graphify_detect.json').read_text())
code_files = []
for f in detect.get('files', {}).get('code', []):
    code_files.extend(collect_files(Path(f)) if Path(f).is_dir() else [Path(f)])

if code_files:
    result = extract(code_files)
    Path('.graphify_ast.json').write_text(json.dumps(result, indent=2))
    print(f'AST: {len(result[\"nodes\"])} nodes, {len(result[\"edges\"])} edges')
else:
    Path('.graphify_ast.json').write_text(json.dumps({'nodes':[],'edges':[]}))
    print('No code files - skipping AST')
"
```

## Step 3 — Semantic extraction (parallel subagents)

Skip if code-only corpus. Check cache first:

```python
python3 -c "
import json
from graphify.cache import check_semantic_cache
from pathlib import Path

detect = json.loads(Path('.graphify_detect.json').read_text())
all_files = [f for files in detect['files'].values() for f in files]
cached_nodes, cached_edges, uncached = check_semantic_cache(all_files)

Path('.graphify_cached.json').write_text(json.dumps({'nodes': cached_nodes, 'edges': cached_edges}))
Path('.graphify_uncached.txt').write_text('\n'.join(uncached))
print(f'Cache: {len(all_files)-len(uncached)} hit, {len(uncached)} to extract')
"
```

Dispatch parallel subagents via delegate_task — one per chunk of 20-25 files. All in ONE function call for parallelism.

Subagent prompt (sub FILE_LIST, CHUNK_NUM, TOTAL_CHUNKS, DEEP_MODE):
```
You are a graphify extraction subagent. Read the files listed and extract a knowledge graph fragment.
Output ONLY valid JSON — no markdown fences, no preamble.

Files (chunk N of TOTAL): FILE_LIST

Rules:
- EXTRACTED: explicit in source (import, call, citation, "see 3.2")
- INFERRED: reasonable inference
- AMBIGUOUS: uncertain — flag for review

Code: semantic edges AST cannot find (call relationships, shared data, arch patterns).
Docs/papers: named concepts, entities, citations.
Images: use vision — UI screenshot (layout, design decisions), chart (metric, trend), diagram (components + connections).

DEEP_MODE: DEEP_MODE_FLAG

Output exactly:
{"nodes":[{"id":"filestem_entityname","label":"Human Readable Name","file_type":"code|document|paper|image","source_file":"relative/path","source_location":null}],"edges":[{"source":"node_id","target":"node_id","relation":"calls|implements|references|cites|conceptually_related_to|shares_data_with","confidence":"EXTRACTED|INFERRED|AMBIGUOUS","source_file":"relative/path","weight":1.0}]}
```

After all return, merge + save cache:
```python
python3 -c "
import json
from graphify.cache import save_semantic_cache
from pathlib import Path

cached = json.loads(Path('.graphify_cached.json').read_text()) if Path('.graphify_cached.json').exists() else {'nodes':[],'edges':[]}
new = json.loads(Path('.graphify_semantic_new.json').read_text()) if Path('.graphify_semantic_new.json').exists() else {'nodes':[],'edges':[]}

all_nodes = cached['nodes'] + new.get('nodes', [])
all_edges = cached['edges'] + new.get('edges', [])
seen = set()
deduped = []
for n in all_nodes:
    if n['id'] not in seen:
        seen.add(n['id'])
        deduped.append(n)

Path('.graphify_semantic.json').write_text(json.dumps({'nodes': deduped, 'edges': all_edges}))
print(f'{len(deduped)} nodes, {len(all_edges)} edges')
"
rm -f .graphify_cached.json .graphify_uncached.txt .graphify_semantic_new.json
```

## Step 4 — Merge + Build + Cluster

```python
python3 -c "
import json
from graphify.build import build_from_json
from graphify.cluster import cluster, score_all
from graphify.analyze import god_nodes, surprising_connections, suggest_questions
from graphify.report import generate
from graphify.export import to_json
from pathlib import Path

ast = json.loads(Path('.graphify_ast.json').read_text())
sem = json.loads(Path('.graphify_semantic.json').read_text())

seen = {n['id'] for n in ast['nodes']}
merged_nodes = list(ast['nodes'])
for n in sem['nodes']:
    if n['id'] not in seen:
        merged_nodes.append(n)
        seen.add(n['id'])

merged = {'nodes': merged_nodes, 'edges': ast['edges'] + sem['edges']}
Path('.graphify_extract.json').write_text(json.dumps(merged))

G = build_from_json(merged)
communities = cluster(G)
cohesion = score_all(G, communities)
gods = god_nodes(G)
surprises = surprising_connections(G, communities)
labels = {cid: f'Community {cid}' for cid in communities}
questions = suggest_questions(G, communities, labels)

detection = json.loads(Path('.graphify_detect.json').read_text())
report = generate(G, communities, cohesion, labels, gods, surprises, detection, {'input': 0, 'output': 0}, 'INPUT_PATH', suggested_questions=questions)
Path('graphify-out/GRAPH_REPORT.md').write_text(report)
to_json(G, communities, 'graphify-out/graph.json')

if G.number_of_nodes() == 0:
    print('ERROR: Graph is empty')
    raise SystemExit(1)
print(f'Graph: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges, {len(communities)} communities')
"
```

## Step 5 — Label communities

Read node labels per community, name each 2-5 words. Regenerate report.

## Step 6 — Generate outputs

```python
python3 -c "
import json
from graphify.build import build_from_json
from graphify.export import to_obsidian, to_canvas, to_html
from pathlib import Path

extraction = json.loads(Path('.graphify_extract.json').read_text())
analysis   = json.loads(Path('.graphify_analysis.json').read_text())
labels_raw = json.loads(Path('.graphify_labels.json').read_text()) if Path('.graphify_labels.json').exists() else {}

G = build_from_json(extraction)
communities = {int(k): v for k, v in analysis['communities'].items()}
cohesion = {int(k): v for k, v in analysis['cohesion'].items()}
labels = {int(k): v for k, v in labels_raw.items()}

n = to_obsidian(G, communities, 'graphify-out/obsidian', community_labels=labels or None, cohesion=cohesion)
print(f'Obsidian vault: {n} notes')

to_canvas(G, communities, 'graphify-out/obsidian/graph.canvas', community_labels=labels or None)
print('Canvas: graphify-out/obsidian/graph.canvas')

if G.number_of_nodes() <= 5000:
    to_html(G, communities, 'graphify-out/graph.html', community_labels=labels or None)
    print('graph.html — open in browser')
"
```

## Step 7 — Query, Path, Explain

**query:**
```python
python3 -c "
import json, sys
import networkx as nx
from networkx.readwrite import json_graph
from pathlib import Path

data = json.loads(Path('graphify-out/graph.json').read_text())
G = json_graph.node_link_graph(data, edges='links')

question = 'QUESTION'
terms = [t.lower() for t in question.split() if len(t) > 3]
scored = sorted([(sum(1 for t in terms if t in G.nodes[n].get('label','').lower()), n) for n in G.nodes()], reverse=True)
start_nodes = [nid for _, nid in scored[:3]]

frontier = set(start_nodes)
subgraph_nodes = set(start_nodes)
subgraph_edges = []
for _ in range(3):
    next_frontier = set()
    for n in frontier:
        for neighbor in G.neighbors(n):
            if neighbor not in subgraph_nodes:
                next_frontier.add(neighbor)
                subgraph_edges.append((n, neighbor))
    subgraph_nodes.update(next_frontier)
    frontier = next_frontier

for nid in sorted(subgraph_nodes, key=lambda n: sum(1 for t in terms if t in G.nodes[n].get('label','').lower()), reverse=True):
    d = G.nodes[nid]
    print(f'  NODE {d.get(\"label\", nid)} [{d.get(\"source_file\",\"\")}]')
for u, v in subgraph_edges:
    if u in subgraph_nodes and v in subgraph_nodes:
        e = G.edges[u, v]
        print(f'  {G.nodes[u].get(\"label\",u)} --{e.get(\"relation\",\"\")}--> {G.nodes[v].get(\"label\",v)}')
"
```

**path:**
```python
python3 -c "
import json, sys
import networkx as nx
from networkx.readwrite import json_graph
from pathlib import Path

data = json.loads(Path('graphify-out/graph.json').read_text())
G = json_graph.node_link_graph(data, edges='links')

def find_node(term):
    term = term.lower()
    scored = sorted([(sum(1 for w in term.split() if w in G.nodes[n].get('label','').lower()), n) for n in G.nodes()], reverse=True)
    return scored[0][1] if scored and scored[0][0] > 0 else None

src = find_node('NODE_A')
tgt = find_node('NODE_B')
if not src or not tgt:
    print('Could not find nodes')
    sys.exit(0)

path = nx.shortest_path(G, src, tgt)
for i, nid in enumerate(path):
    label = G.nodes[nid].get('label', nid)
    if i < len(path) - 1:
        edge = G.edges[nid, path[i+1]]
        print(f'  {label} --{edge.get(\"relation\",\"\")}-->')
    else:
        print(f'  {label}')
"
```

## Step 8 — Save manifest + cleanup

```python
python3 -c "
from graphify.detect import save_manifest
from pathlib import Path
import json

detect = json.loads(Path('.graphify_detect.json').read_text())
save_manifest(detect['files'])
print('Done. graphify-out/: obsidian/, graph.html, graph.json, GRAPH_REPORT.md')
"
rm -f .graphify_detect.json .graphify_extract.json .graphify_ast.json .graphify_semantic.json .graphify_analysis.json .graphify_labels.json
```

## Output structure

```
graphify-out/
├── obsidian/          — open as vault in Obsidian
├── graph.html          — interactive vis.js HTML (open in browser)
├── graph.json          — persistent graph for future queries
├── GRAPH_REPORT.md     — god nodes, surprises, suggested questions
└── cache/              — SHA256 cache for --update
```