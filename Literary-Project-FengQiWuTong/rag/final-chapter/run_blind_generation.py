"""Run blinded packets against one fixed OpenAI-compatible chat endpoint.

The runner deliberately does not score or reveal conditions. Failed requests
are recorded and are never silently retried into a cherry-picked sample.
"""

import argparse
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path


def request_once(endpoint, api_key, payload, timeout):
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.status, json.loads(response.read().decode("utf-8"))


def extract_content(response):
    try:
        return response["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise ValueError("Endpoint response lacks choices[0].message.content") from exc


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--packets", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--endpoint", default=os.getenv("BLIND_MODEL_ENDPOINT"))
    parser.add_argument("--model", default=os.getenv("BLIND_MODEL_NAME"))
    parser.add_argument("--repeats", type=int, default=5)
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--max-tokens", type=int, default=500)
    parser.add_argument("--seed-base", type=int, default=73100)
    parser.add_argument("--timeout", type=int, default=120)
    args = parser.parse_args()

    if not args.endpoint or not args.model:
        parser.error("Set --endpoint and --model (or BLIND_MODEL_ENDPOINT/BLIND_MODEL_NAME).")
    if not 1 <= args.repeats <= 20:
        parser.error("--repeats must be between 1 and 20.")
    if not 1 <= args.max_tokens <= 2000:
        parser.error("--max-tokens must be between 1 and 2000.")

    args.out.mkdir(parents=True, exist_ok=True)
    api_key = os.getenv("BLIND_MODEL_API_KEY", "")
    records = []
    for packet_id in ("A", "B"):
        packet = json.loads((args.packets / f"packet-{packet_id}.json").read_text(encoding="utf-8"))
        for run_index in range(1, args.repeats + 1):
            seed = args.seed_base + run_index
            payload = {
                "model": args.model,
                "messages": [
                    {"role": "system", "content": "严格依据上下文完成任务，不补充外部知识。"},
                    {"role": "user", "content": packet["prompt"] + "\n\n上下文：\n" + packet["context"]},
                ],
                "temperature": args.temperature,
                "max_tokens": args.max_tokens,
                "seed": seed,
                "response_format": {"type": "json_object"},
            }
            started = time.time()
            record = {
                "packet_id": packet_id,
                "run_index": run_index,
                "seed": seed,
                "context_sha256": packet["context_sha256"],
                "model": args.model,
                "temperature": args.temperature,
                "max_tokens": args.max_tokens,
            }
            try:
                status, response = request_once(args.endpoint, api_key, payload, args.timeout)
                record.update({
                    "status": "success",
                    "http_status": status,
                    "content": extract_content(response),
                    "usage": response.get("usage"),
                    "response_model": response.get("model"),
                })
            except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
                record.update({"status": "failure", "error_type": type(exc).__name__, "error": str(exc)})
            record["elapsed_seconds"] = round(time.time() - started, 3)
            records.append(record)

    manifest = {
        "schema": "fengqiwutong-blind-generations/v1",
        "still_blinded": True,
        "endpoint_recorded": False,
        "configuration": {
            "model": args.model,
            "repeats_per_packet": args.repeats,
            "temperature": args.temperature,
            "max_tokens": args.max_tokens,
            "seed_base": args.seed_base,
        },
        "records": records,
    }
    destination = args.out / "generations.json"
    destination.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    success = sum(record["status"] == "success" for record in records)
    print(json.dumps({"output": str(destination), "success": success, "failure": len(records) - success}, ensure_ascii=False))


if __name__ == "__main__":
    main()
