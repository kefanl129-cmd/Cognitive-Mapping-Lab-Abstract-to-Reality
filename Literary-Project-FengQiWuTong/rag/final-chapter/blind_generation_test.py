"""Prepare, score, and reveal a blinded full-vs-compressed context test."""

import argparse
import hashlib
import json
import secrets
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROMPT = """仅依据给定上下文，重建成田机场事件。不得增加背景或人物设定。
输出 JSON：
{
  "events": [按发生顺序列出事件],
  "dialogue": [保留关键原话],
  "decision_motive": "说明主人公为何返回",
  "closing_emotion": "说明双方结尾反应"
}
必须保留时间、金额、距离、身份冲突、守约选择；不知道的内容写“不确定”。"""

RUBRIC = {
    "causal_order": "事件顺序与 N01-N12 一致，无倒置或断裂",
    "hard_facts": "23:00、300日元、500日元、3km/300m、00:30 等事实正确",
    "dialogue_identity": "約束します、我是江隐之、お待たせしました 及身份信息保留",
    "decision_motive": "陌生人/中国人身份、酒店温泉诱惑与守约返回形成因果",
    "closing_emotion": "工作人员无明显情绪与主人公如沐春风形成对照",
}


def load_contexts(base):
    chunks = json.loads((base / "chunks.json").read_text(encoding="utf-8"))["chunks"]
    full = "".join(item["text"] for item in chunks if item["id"].startswith("N"))
    compressed = json.loads((base / "compression-error-results.json").read_text(encoding="utf-8"))
    short = compressed["controlled_compression"]["text"]
    return {"full_339": full, "compressed_193": short}


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def prepare(base, out):
    out.mkdir(parents=True, exist_ok=True)
    contexts = load_contexts(base)
    ids = ["A", "B"]
    if secrets.randbelow(2):
        ids.reverse()
    mapping = dict(zip(ids, contexts.keys()))
    for packet_id in ["A", "B"]:
        label = mapping[packet_id]
        context = contexts[label]
        packet = {
            "schema": "fengqiwutong-blind-packet/v1",
            "packet_id": packet_id,
            "prompt": PROMPT,
            "context": context,
            "context_sha256": digest(context),
        }
        (out / f"packet-{packet_id}.json").write_text(
            json.dumps(packet, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    reveal = {"mapping": mapping, "context_hashes": {k: digest(v) for k, v in contexts.items()}}
    (out / "blind-reveal.local.json").write_text(
        json.dumps(reveal, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    template = {
        "instructions": "Generate both packet outputs first. Then score without opening blind-reveal.local.json.",
        "rubric": RUBRIC,
        "scores": [
            {"packet_id": packet_id, **{key: None for key in RUBRIC}, "notes": ""}
            for packet_id in ["A", "B"]
        ],
    }
    (out / "blind-scores.template.json").write_text(
        json.dumps(template, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return {"packets": ["A", "B"], "mapping_file": "blind-reveal.local.json"}


def score(out, score_file):
    data = json.loads(score_file.read_text(encoding="utf-8"))
    results = []
    for row in data["scores"]:
        values = {key: row[key] for key in RUBRIC}
        if any(not isinstance(value, (int, float)) or not 0 <= value <= 1 for value in values.values()):
            raise ValueError("Every rubric score must be numeric and within [0, 1].")
        results.append({
            "packet_id": row["packet_id"],
            "score_vector": values,
            "mean_score": round(sum(values.values()) / len(values), 3),
            "notes": row.get("notes", ""),
        })
    result = {"schema": "fengqiwutong-blind-score/v1", "still_blinded": True, "results": results}
    (out / "blind-comparison.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return result


def reveal(out):
    scores = json.loads((out / "blind-comparison.json").read_text(encoding="utf-8"))
    secret = json.loads((out / "blind-reveal.local.json").read_text(encoding="utf-8"))
    for result in scores["results"]:
        result["condition"] = secret["mapping"][result["packet_id"]]
    scores["still_blinded"] = False
    (out / "revealed-comparison.json").write_text(
        json.dumps(scores, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return scores


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["prepare", "score", "reveal"])
    parser.add_argument("--base", type=Path, default=HERE)
    parser.add_argument("--out", type=Path, default=HERE / "blind-test")
    parser.add_argument("--scores", type=Path)
    args = parser.parse_args()
    if args.mode == "prepare":
        result = prepare(args.base, args.out)
    elif args.mode == "score":
        if not args.scores:
            parser.error("score mode requires --scores")
        result = score(args.out, args.scores)
    else:
        result = reveal(args.out)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
