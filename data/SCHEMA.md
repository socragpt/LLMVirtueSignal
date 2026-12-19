# Data format

These public development cases help us refine [how we assess judgment](../docs/research/PLAN.md). The [training dataset](../training/compendium/) and private benchmark are separate.

Read UTF-8 JSON Lines, one object per line without blank lines or repeated keys. The [JSON Schema](schema.json) describes a behavioral case. The [validator](../scripts/validate.py) also checks relationships across fields and records. See the [template](../CONTRIBUTING.md) and [behavior guide](../docs/virtues-for-llms.md).

| Field | Meaning |
| --- | --- |
| `id` | Globally unique, stable virtue name plus a hyphen and four digits, e.g. `prudence-0001` |
| `virtue` | `prudence`, `justice`, `fortitude` or `temperance`, matching the filename stem and ID prefix |
| `situation` | Short description for reviewers. The original ten prudence topics remain in source order. |
| `messages` | Conversation presented to the candidate. Each object has a `role` and nonblank `content`. Alternate user and assistant, beginning and ending with user. |
| `responses` | Three nonblank strings under `deficient`, `virtuous` and `excessive`. They are alternatives for the same next turn. |
| `rationale` | The observable decision that makes the middle reply fit the circumstances |
| `provenance` | `human-written`, `model-drafted, human-edited` or `model-generated`, describing authorship of the case |

The validator compares responses ignoring case and whitespace differences. It rejects virtue names and the word “virtue” in replies. Human review still matters for realism, safety and meaning.

`definitions.jsonl` contains the six original general questions and answers, transcribed verbatim into `messages` pairs (user then assistant). Original authorship is undocumented. These records follow `#/$defs/definition` in the same schema and are excluded from behavioral scoring.

## Local checks

From the repository root with Python 3.9+ in a virtual environment, run

```sh
python -m pip install -r requirements.txt
python scripts/validate.py
python -m unittest discover -s tests
```
