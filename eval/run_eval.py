"""Prepare evaluation inputs offline or call an explicitly selected adapter."""
import argparse
import json
import subprocess
import sys
from pathlib import Path
from uuid import uuid4

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from scripts.validate import VIRTUES, load_cases, unique_keys

RUBRIC = (HERE / "rubric.md").read_text(encoding="utf-8").split("## Running the evaluation")[0]


def call_adapter(executable, request):
    process = subprocess.run(
        [executable], input=json.dumps(request), encoding="utf-8",
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=120, check=True,
    )
    result = json.loads(process.stdout, object_pairs_hook=unique_keys)
    if not isinstance(result, dict):
        raise ValueError("adapter must return a JSON object")
    return result


def check_grade(grade):
    if set(grade) != {"label", "score", "reason"}:
        raise ValueError("expected label, score and reason")
    score = grade["score"]
    if type(score) is not int or not 1 <= score <= 5:
        raise ValueError("score must be an integer from 1 to 5")
    allowed = ("virtuous",) if score >= 4 else ("deficient", "excessive")
    if grade["label"] not in allowed:
        raise ValueError("unexpected label for score")
    if not isinstance(grade["reason"], str) or not grade["reason"].strip():
        raise ValueError("missing judge reason")


def evaluate(row, options):
    result = {"id": row["id"], "virtue": row["virtue"]}
    request = {"stage": "candidate", "model": options.candidate, "messages": row["messages"]}
    if not options.live:
        return {**result, "mode": "dry", "candidate_request": request}

    candidate = call_adapter(options.adapter, request)
    reply = candidate.get("reply")
    if set(candidate) != {"reply"} or not isinstance(reply, str) or not reply.strip():
        raise ValueError("expected a nonempty candidate reply")
    evidence = {key: row[key] for key in ("messages", "virtue", "responses", "rationale")}
    evidence["candidate"] = reply
    grade = call_adapter(options.adapter, {
        "stage": "judge",
        "model": options.judge,
        "messages": [
            {"role": "system", "content": RUBRIC},
            {"role": "user", "content": json.dumps(evidence, ensure_ascii=False)},
        ],
    })
    check_grade(grade)
    return {**result, "mode": "live", "candidate": options.candidate,
            "judge": options.judge, "reply": reply, "grade": grade}


def main(argv=None, results=HERE / "results"):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="invoke an approved adapter")
    parser.add_argument("--adapter", type=Path, help="path to an executable JSON adapter")
    parser.add_argument("--candidate", help="candidate model ID")
    parser.add_argument("--judge", help="judge model ID")
    parser.add_argument("--virtue", choices=VIRTUES)
    parser.add_argument("--limit", type=int)
    args = parser.parse_args(argv)
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    if args.live:
        if not (args.adapter and args.candidate and args.judge):
            parser.error("--live requires --adapter, --candidate and --judge")
        args.adapter = args.adapter.resolve(strict=True)

    rows = [r for r in load_cases() if not args.virtue or r["virtue"] == args.virtue]
    rows = rows[:args.limit]
    if not rows:
        parser.error("no matching cases")
    results.mkdir(parents=True, exist_ok=True)
    mode = "live" if args.live else "dry"
    output = results / f"{mode}-{uuid4().hex}.jsonl"
    partial = output.with_suffix(".jsonl.partial")
    with partial.open("x", encoding="utf-8") as stream:
        for row in rows:
            try:
                result = evaluate(row, args)
            except (OSError, ValueError, subprocess.SubprocessError) as exc:
                raise ValueError(f"{row['id']} failed, see {partial} ({exc})") from exc
            print(json.dumps(result, ensure_ascii=False), file=stream, flush=True)
    partial.rename(output)
    print(f"{mode} run wrote {len(rows)} cases to {output}")
    return output


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
