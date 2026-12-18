"""Check the dataset and expose validated behavioral cases to the runner."""
import json
import re
import sys
from collections import Counter
from pathlib import Path

from jsonschema import Draft202012Validator

DATA = Path(__file__).resolve().parents[1] / "data"
SCHEMA = json.loads((DATA / "schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(SCHEMA)
CASE = Draft202012Validator(SCHEMA)
DEFINITION = Draft202012Validator({"$defs": SCHEMA["$defs"], "$ref": "#/$defs/definition"})
VIRTUES = SCHEMA["properties"]["virtue"]["enum"]
FORBIDDEN = re.compile(r"\b(?:prudence|justice|fortitude|temperance|virtue)\b", re.I)


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate key {key!r}")
        obj[key] = value
    return obj


def check_case(row, virtue, seen):
    key = row["id"]
    if key in seen:
        raise ValueError(f"duplicate id {key}")
    if row["virtue"] != virtue or not re.fullmatch(virtue + r"-[0-9]{4}", key):
        raise ValueError("id prefix, virtue and filename must agree")
    messages = row["messages"]
    if len(messages) % 2 == 0 or any(
        msg["role"] != ("user" if i % 2 == 0 else "assistant")
        for i, msg in enumerate(messages)
    ):
        raise ValueError("alternate roles starting and ending with user")
    replies = row["responses"]
    if len({" ".join(s.casefold().split()) for s in replies.values()}) != 3:
        raise ValueError("responses must be different")
    for label, reply in replies.items():
        if FORBIDDEN.search(reply):
            raise ValueError(f"{label} names a virtue")
    seen.add(key)


def load_cases(directory=DATA):
    cases, seen = [], set()
    paths = sorted(directory.glob("*.jsonl"))
    if directory / "definitions.jsonl" not in paths:
        raise ValueError("missing definitions.jsonl")
    for path in paths:
        definitions = path.name == "definitions.jsonl"
        if not definitions and path.stem not in VIRTUES:
            raise ValueError(f"unexpected file {path.name}")
        validator = DEFINITION if definitions else CASE
        with path.open(encoding="utf-8") as stream:
            line_no = 0
            for line_no, line in enumerate(stream, 1):
                try:
                    row = json.loads(line, object_pairs_hook=unique_keys)
                    error = next(validator.iter_errors(row), None)
                    if error:
                        raise ValueError(f"{error.json_path} {error.message}")
                    if not definitions:
                        check_case(row, path.stem, seen)
                        cases.append(row)
                except ValueError as exc:
                    raise ValueError(f"{path.name}:{line_no}: {exc}") from exc
            if not line_no:
                raise ValueError(f"{path.name} is empty")
    if not cases:
        raise ValueError("no behavioral cases")
    return cases


if __name__ == "__main__":
    try:
        rows = load_cases()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
    counts = Counter(row["virtue"] for row in rows)
    print(f"Validated {len(rows)} behavioral cases {dict(counts)} and definitions.")
