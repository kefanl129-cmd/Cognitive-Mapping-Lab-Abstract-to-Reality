import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
SOURCE=(HERE/"../../source-text/最终章_春夏秋冬.md").resolve()
chunks=json.loads((HERE/"chunks.json").read_text(encoding="utf-8"))
graph=json.loads((HERE/"graph.json").read_text(encoding="utf-8"))
text=SOURCE.read_text(encoding="utf-8")

ids=[c["id"] for c in chunks["chunks"]]
assert len(ids)==len(set(ids)), "duplicate chunk ids"
assert set(ids)==set(graph["nodes"]), "chunk and graph node sets differ"
for chunk in chunks["chunks"]:
    assert chunk["text"] in text, f'non-verbatim chunk: {chunk["id"]}'
for edge in graph["edges"]:
    assert edge["from"] in ids and edge["to"] in ids, f'unknown edge node: {edge}'
assert set(graph["protected_nodes"]).issubset(ids)
assert set(graph["known_visual_shortcut"]).issubset(ids)
print(json.dumps({
    "status":"PASS",
    "source":str(SOURCE),
    "chunk_count":len(ids),
    "edge_count":len(graph["edges"]),
    "protected_count":len(graph["protected_nodes"]),
    "all_chunks_verbatim":True
},ensure_ascii=False,indent=2))
