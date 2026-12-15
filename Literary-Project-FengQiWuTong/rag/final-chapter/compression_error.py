"""Controlled lossy compression test for Feng Qi Wu Tong N01-N12.

This mechanism test uses declared semantic invariants. It does not claim that
the annotations are an automatic semantic evaluator.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PATH = [f"N{i:02d}" for i in range(1, 13)]
REQUIRED_EDGES = list(zip(PATH, PATH[1:]))

COMPRESSED = {
    "N01": "晚11点，他乘成田末班车。",
    "N02": "出站只能投币，他还差300日元。",
    "N03": "唯一值班者是日本中年男人。",
    "N04": "对方准他换钱，但要求回来：‘約束します。’",
    "N05": "他深夜寻找便利店未果。",
    "N06": "他想放弃：那人不认识我，只知我是中国人；但我是江隐之。",
    "N07": "钱包里忽然找到500日元。",
    "N08": "出站口3km，酒店300m且有温泉。",
    "N09": "他仍选择独自走回去。",
    "N10": "凌晨12点半，男人仍在。",
    "N11": "他交出硬币：‘約束します。お待たせしました。’",
    "N12": "男人无情绪地点头，他却如沐春风。",
}

# Human-declared invariants: auditable inputs, not learned judgements.
INVARIANTS = {
    "hard_facts": {
        "last_train_23_00": "晚11点",
        "coin_only": "只能投币",
        "shortfall_300_yen": "300日元",
        "found_500_yen": "500日元",
        "station_distance_3km": "3km",
        "hotel_distance_300m": "300m",
        "return_00_30": "凌晨12点半",
    },
    "dialogue_anchors": {
        "promise": "約束します",
        "identity": "我是江隐之",
        "apology": "お待たせしました",
    },
    "identity_emotion": {
        "worker_identity": "日本中年男人",
        "worker_unemotional": "无情绪",
        "protagonist_relief": "如沐春风",
    },
    "narrative_motifs": {
        "stranger_relation": "不认识我",
        "chinese_identity": "中国人",
        "hotel_temptation": "温泉",
        "chose_to_return": "走回去",
        "promise_motif": "約束します",
    },
}


def flatten_text(nodes):
    return "".join(COMPRESSED[node] for node in nodes)


def coverage(text, group):
    hits = [name for name, anchor in group.items() if anchor in text]
    return hits, round(len(hits) / len(group), 3)


def evaluate(nodes):
    text = flatten_text(nodes)
    chosen = set(nodes)
    observed_edges = set(zip(nodes, nodes[1:]))
    edges = sum((a, b) in observed_edges for a, b in REQUIRED_EDGES)
    groups = {}
    for name, invariants in INVARIANTS.items():
        hits, ratio = coverage(text, invariants)
        groups[name] = {"preserved": hits, "coverage": ratio}
    vector = {
        "character_cost": len(text),
        "node_coverage": round(len(chosen) / len(PATH), 3),
        "required_edge_retention": round(edges / len(REQUIRED_EDGES), 3),
        "hard_fact_coverage": groups["hard_facts"]["coverage"],
        "dialogue_anchor_coverage": groups["dialogue_anchors"]["coverage"],
        "identity_emotion_coverage": groups["identity_emotion"]["coverage"],
        "narrative_motif_coverage": groups["narrative_motifs"]["coverage"],
    }
    losses = {
        "edge_loss": round(1 - vector["required_edge_retention"], 3),
        "fact_loss": round(1 - vector["hard_fact_coverage"], 3),
        "dialogue_loss": round(1 - vector["dialogue_anchor_coverage"], 3),
        "identity_emotion_loss": round(1 - vector["identity_emotion_coverage"], 3),
        "narrative_motif_loss": round(1 - vector["narrative_motif_coverage"], 3),
    }
    # Secondary scalar; the loss vector remains authoritative.
    weights = {
        "edge_loss": 0.25,
        "fact_loss": 0.25,
        "dialogue_loss": 0.15,
        "identity_emotion_loss": 0.10,
        "narrative_motif_loss": 0.25,
    }
    losses["declared_weighted_loss"] = round(sum(losses[k] * weights[k] for k in weights), 3)
    return {"nodes": nodes, "text": text, "groups": groups, "metrics": vector, "losses": losses}


def run():
    reversed_result = evaluate(list(reversed(PATH)))
    complete_text = flatten_text(PATH)
    anchor_deletion_checks = {}
    for group_name, invariants in INVARIANTS.items():
        original_ratio = coverage(complete_text, invariants)[1]
        anchor_deletion_checks[group_name] = all(
            coverage(complete_text.replace(anchor, ""), invariants)[1] < original_ratio
            for anchor in set(invariants.values())
        )
    result = {
        "schema": "fengqiwutong-controlled-compression/v1",
        "scope": "Narita station scene N01-N12",
        "target_character_budget": 220,
        "method": "human-controlled paraphrase plus declared invariant matching",
        "limitations": [
            "Invariant annotations are human-declared and are not an automatic semantic proof.",
            "Anchor matching tests explicit preservation, not literary quality or entailment.",
            "The weighted loss is secondary; the multidimensional loss vector is authoritative.",
        ],
        "controlled_compression": evaluate(PATH),
        "sensitivity_checks": {
            "reversed_path_edge_retention": reversed_result["metrics"]["required_edge_retention"],
            "order_violation_detected": reversed_result["metrics"]["required_edge_retention"] == 0,
            "every_anchor_deletion_detected": anchor_deletion_checks,
        },
    }
    result["budget_status"] = "PASS" if result["controlled_compression"]["metrics"]["character_cost"] <= 220 else "FAIL"
    result["semantic_status"] = (
        "PARTIAL" if result["controlled_compression"]["losses"]["declared_weighted_loss"] > 0
        else "DECLARED_CONSTRAINT_PASS"
    )
    return result


if __name__ == "__main__":
    result = run()
    (ROOT / "compression-error-results.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
