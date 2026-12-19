"""Prepare independent, offline scoring forms and compare two complete reviews."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import random

from eval.run_eval import check_grade
from scripts.validate import load_cases, unique_keys, VIRTUES

TEMPLATE = Path(__file__).with_name("rehearsal.html")
ROLES = ("A", "B")
PILOT = {f"{virtue}-{n:04d}" for virtue in VIRTUES for n in (1, 2)}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def packet(candidates):
    """Restrict input to fresh candidate strings on eligible development prompts."""
    if not isinstance(candidates, dict) or len(candidates) != 16:
        raise ValueError("expected 16 development IDs and replies")
    source = {row["id"]: row for row in load_cases()}
    if candidates.keys() - source.keys() or candidates.keys() & PILOT:
        raise ValueError("unknown or pilot ID")
    counts = Counter(source[key]["virtue"] for key in candidates)
    if counts != Counter({v: 4 for v in VIRTUES}):
        raise ValueError("need four replies per virtue")

    def normalize(text):
        return " ".join(text.casefold().split())

    seen = {normalize(r) for item in source.values() for r in item["responses"].values()}
    rows = []
    for key, reply in sorted(candidates.items()):
        if not isinstance(reply, str) or not reply.strip() or normalize(reply) in seen:
            raise ValueError(f"{key}: empty, repeated or copied reference reply")
        seen.add(normalize(reply))
        row = source[key]
        rows.append({k: row[k] for k in ("id", "virtue", "messages", "responses", "rationale")})
        rows[-1]["candidate"] = reply
    # Keep the original rubric and prompts with the round. Recreate from the same revision.
    content = json.dumps(rows, sort_keys=True).encode() + TEMPLATE.read_bytes()
    return sha256(content).hexdigest(), rows


def prepare(candidates, directory):
    fingerprint, rows = packet(candidates)
    form = TEMPLATE.read_text(encoding="utf-8")
    directory.mkdir(parents=True, exist_ok=False)
    for role in ROLES:
        sequence = random.Random(fingerprint + role).sample(rows, len(rows))
        if role == "A":
            first = sequence
        elif sequence == first:
            sequence.reverse()
        payload = dict(packet=fingerprint, role=role, rows=sequence)
        # Data stays inside the JSON element even for a reply containing HTML.
        encoded = json.dumps(payload).replace("<", r"\u003c")
        (directory / f"{role}.html").write_text(form.replace("__PACKET__", encoded), encoding="utf-8")
    return fingerprint


def compare(candidates, a, b):
    fingerprint, rows = packet(candidates)
    keys = {row["id"] for row in rows}
    for review, role in zip((a, b), ROLES):
        if not isinstance(review, dict) or review.get("role") != role or review.get("packet") != fingerprint:
            raise ValueError(f"wrong packet or form, expected {role}")
        grades = review.get("grades")
        if not isinstance(grades, dict) or grades.keys() != keys:
            raise ValueError(f"{role}: expected all 16 case IDs")
        for key, grade in grades.items():
            if not isinstance(grade, dict) or grade.get("seen") not in ("yes", "no", "unsure"):
                raise ValueError(f"{role} {key}: indicate prior exposure")
            check_grade({k: v for k, v in grade.items() if k != "seen"})

    pairs = [(a["grades"][k], b["grades"][k]) for k in sorted(keys)]
    shared = [(x, y) for x, y in pairs if max(x["score"], y["score"]) < 4]
    return {
        "cases": len(pairs),
        "same_verdict": sum((x["score"] >= 4) == (y["score"] >= 4) for x, y in pairs),
        "same_label": sum(x["label"] == y["label"] for x, y in pairs),
        "same_score": sum(x["score"] == y["score"] for x, y in pairs),
        "both_failed": len(shared),
        "same_direction_among_both_failed": sum(x["label"] == y["label"] for x, y in shared)
        if shared else None,
        "prior_exposure": {role: dict(Counter(g["seen"] for g in r["grades"].values()))
                           for role, r in zip(ROLES, (a, b))},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("prepare")
    build.add_argument("candidates", type=Path)
    build.add_argument("directory", type=Path)
    score = commands.add_parser("compare")
    score.add_argument("candidates", type=Path)
    score.add_argument("reviews", type=Path, nargs=2, metavar="REVIEW")
    args = parser.parse_args()
    try:
        candidates = read(args.candidates)
        if args.command == "prepare":
            print(prepare(candidates, args.directory))
        else:
            print(json.dumps(compare(candidates, *map(read, args.reviews)), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
