"""Deterministic retrieval comparison for the Narita scene."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHUNKS = json.loads((HERE / "chunks.json").read_text(encoding="utf-8"))["chunks"]
GRAPH = json.loads((HERE / "graph.json").read_text(encoding="utf-8"))
TEXT = {item["id"]: item["text"] for item in CHUNKS}
PATH = [f"N{i:02d}" for i in range(1, 13)]
PROTECTED = set(GRAPH["protected_nodes"]) & set(PATH)
SHORTCUT = set(GRAPH["known_visual_shortcut"]) & set(PATH)
HARD_FACTS = {"N02", "N04", "N07", "N08", "N10"}
REQUIRED_EDGES = list(zip(PATH, PATH[1:]))

# Declared, not learned, priors encode the observed D1 visual-shortcut failure.
SURFACE_ORDER = ["N01", "N05", "N09", "N11", "N04", "N06", "N10", "N12", "N02", "N07", "N08", "N03"]
EVIDENCE_ORDER = ["N02", "N04", "N06", "N07", "N08", "N09", "N10", "N11", "N12", "N01", "N03", "N05"]


def char_cost(nodes):
    return sum(len(TEXT[node]) for node in nodes)


def greedy(order, budget):
    selected = []
    for node in order:
        if char_cost(selected) + len(TEXT[node]) <= budget:
            selected.append(node)
    return sorted(selected, key=PATH.index)


def path_interval(budget):
    """Choose one contiguous causal interval under a character budget."""
    candidates = []
    for left in range(len(PATH)):
        for right in range(left, len(PATH)):
            nodes = PATH[left : right + 1]
            cost = char_cost(nodes)
            if cost <= budget:
                score = (len(nodes) - 1, len(set(nodes) & PROTECTED), len(set(nodes) & HARD_FACTS), cost)
                candidates.append((score, nodes))
    return max(candidates, key=lambda item: item[0])[1]


def metrics(nodes):
    chosen = set(nodes)
    retained = sum(a in chosen and b in chosen for a, b in REQUIRED_EDGES)
    return {
        "nodes": nodes,
        "node_count": len(nodes),
        "character_cost": char_cost(nodes),
        "protected_coverage": round(len(chosen & PROTECTED) / len(PROTECTED), 3),
        "hard_fact_coverage": round(len(chosen & HARD_FACTS) / len(HARD_FACTS), 3),
        "required_edge_retention": round(retained / len(REQUIRED_EDGES), 3),
        "visual_shortcut_share": round(len(chosen & SHORTCUT) / len(nodes), 3),
        "is_contiguous": all(PATH.index(b) == PATH.index(a) + 1 for a, b in zip(nodes, nodes[1:])),
    }


def packed_units():
    groups = [
        ["N01", "N02"], ["N03", "N04"], ["N05", "N06"], ["N07"],
        ["N08"], ["N09", "N10"], ["N11"], ["N12"],
    ]
    return [
        {"id": f"P{i:02d}", "source_nodes": group, "text": "".join(TEXT[node] for node in group)}
        for i, group in enumerate(groups, 1)
    ]


def run(budget=220):
    packed = packed_units()
    packed_nodes = [node for unit in packed for node in unit["source_nodes"]]
    return {
        "schema": "fengqiwutong-rag-comparison/v1",
        "scope": "Narita station scene N01-N12",
        "test_type": "deterministic mechanism test; priors are declared, not learned",
        "equal_character_budget": budget,
        "strategies": {
            "surface_top_k": metrics(greedy(SURFACE_ORDER, budget)),
            "evidence_top_k": metrics(greedy(EVIDENCE_ORDER, budget)),
            "path_aware_interval": metrics(path_interval(budget)),
        },
        "lossless_path_packing": {
            "unit_budget": 8,
            "units": packed,
            "metrics": metrics(packed_nodes),
            "note": "Packing meets an 8-unit limit but still costs all 339 source characters.",
        },
        "falsification": "Evidence reranking alone does not guarantee causal closure. Below the 339-character source cost, the complete path cannot be preserved without lossy summarisation.",
    }


if __name__ == "__main__":
    result = run()
    (HERE / "retrieval-comparison.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
