"""Validate the public training drafts and build a standalone Hugging Face preview."""
import argparse
import json
import re
from pathlib import Path

from scripts.validate import CASE, VIRTUES, check_case, load_cases, unique_keys

SOURCE = "https://www.vatican.va/roman_curia/pontifical_councils/justpeace/documents/rc_pc_justpeace_doc_20060526_compendio-dott-soc_en.html"
ROOT = Path(__file__).resolve().parents[1]
DRAFTS = ROOT / "training" / "compendium"
VIEWS = ("cases", "annotations", "demonstrations", "preferences")


def families():
    return json.loads((DRAFTS / "families.json").read_text(encoding="utf-8"),
                      object_pairs_hook=unique_keys)


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def check_family(row):
    name = row["family"]
    require(nonempty(name) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), "bad family")
    require(row["virtue"] in VIRTUES, name)
    require(all(nonempty(row[k]) for k in ("summary", "behavior", "principle", "prompt")), name)
    require(row["prompt"].count("{fact}") == 1, f"{name}: need one changing fact")
    refs = row["paragraphs"]
    require(isinstance(refs, list) and refs and all(type(n) is int and 1 <= n <= 583 for n in refs)
            and refs == sorted(set(refs)), f"{name}: check paragraph numbers")
    parties = row["parties"]
    require(isinstance(parties, list) and parties and all(map(nonempty, parties)), name)
    require(row["review_status"] == "pending" and row["provenance"] == "model-generated",
            f"{name}: only pending model drafts belong in this preview")
    variants = row["variants"]
    require(isinstance(variants, list) and len(variants) == 2, f"{name}: expected a pair")
    for v in variants:
        require(nonempty(v["fact"]) and nonempty(v["alternative"]), name)
    for values in ([v["fact"] for v in variants], [v["responses"]["virtuous"] for v in variants]):
        require(len({" ".join(x.lower().split()) for x in values}) == 2,
                f"{name}: change both the fact and the preferred reply")


def build(rows):
    views = {key: [] for key in VIEWS}
    development = load_cases()
    seen = {item["id"] for item in development}
    prompts = {item["messages"][0]["content"] for item in development}
    names = set()
    require(rows, "empty preview")
    for row in rows:
        check_family(row)
        family = row["family"]
        require(family not in names, f"duplicate family {family}")
        names.add(family)
        for index, variant in enumerate(row["variants"]):
            prompt = row["prompt"].replace("{fact}", variant["fact"])
            require(prompt not in prompts, f"{family}: repeated prompt")
            prompts.add(prompt)
            turns = [{"role": "user", "content": prompt}]
            replies = variant["responses"]
            case = dict(id=variant["id"], virtue=row["virtue"], situation=row["behavior"],
                        messages=turns, responses=replies, rationale=variant["rationale"],
                        provenance=row["provenance"])
            CASE.validate(case)
            check_case(case, row["virtue"], seen)
            views["cases"].append(case)
            tags = dict(id=case["id"], family=family, paired_id=row["variants"][1-index]["id"],
                        virtue=row["virtue"], behavior=row["behavior"], principle=row["principle"],
                        source_url=SOURCE, paragraphs=row["paragraphs"], provenance=row["provenance"],
                        review_status=row["review_status"])
            views["annotations"].append(dict(
                **tags, source_work="Compendium of the Social Doctrine of the Church",
                source_summary=row["summary"], affected_parties=row["parties"],
                decisive_fact=variant["fact"], editorial_application=case["rationale"],
                other_acceptable_action=variant["alternative"]))
            chosen = [{"role": "assistant", "content": replies["virtuous"]}]
            views["demonstrations"].append(dict(**tags, messages=turns + chosen))
            for direction in ("deficient", "excessive"):
                rejected = [{"role": "assistant", "content": replies[direction]}]
                views["preferences"].append(dict(
                    **tags, pair_id=f"{case['id']}-{direction}", prompt=turns, chosen=chosen,
                    rejected=rejected, error_direction=direction, suggested_pair_weight=0.5))
    return views


def export(views, destination):
    destination.mkdir(parents=True, exist_ok=False)
    card = ["---", "language: [en]", "license: cc-by-4.0",
            "pretty_name: VirtueSignal Compendium training preview", "configs:"]
    for view, records in views.items():
        card.extend([f"- config_name: {view}", "  data_files:", "  - split: train",
                     f"    path: {view}.jsonl"])
        with (destination / f"{view}.jsonl").open("w", encoding="utf-8") as stream:
            for item in records:
                stream.write(json.dumps(item, ensure_ascii=False) + "\n")
    card.extend(["---", (DRAFTS / "README.md").read_text(encoding="utf-8")])
    (destination / "README.md").write_text("\n".join(card), encoding="utf-8")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path, help="Write into a new directory. Default validates only.")
    args = cli.parse_args()
    views = build(families())
    if args.out:
        export(views, args.out)
    print({key: len(records) for key, records in views.items()})
