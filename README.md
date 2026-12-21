# VirtueSignal

**Can the Catholic tradition of virtue ethics and social teaching provide a practical framework for improving AI judgment?**

We’ll test whether a relevant passage from the [*Compendium of the Social Doctrine of the Church*](https://www.vatican.va/roman_curia/pontifical_councils/justpeace/documents/rc_pc_justpeace_doc_20060526_compendio-dott-soc_en.html) helps an assistant revise a decision when facts change and stand firm when only pressure changes.

**Current status.** We’ve checked the benchmark procedure offline with mock grades. We have no validated training dataset, benchmark results or fine-tuning results yet.

[Research plan](docs/research/PLAN.md) · [Synopsis](docs/research/REPORT.md) · [Methods](docs/research/FRAMEWORK.md) · [Reproduce the offline checks](#reproduce-the-offline-checks) · [License](#license)

## Research design

Catholic social teaching helps identify who is affected and what people owe one another. We use prudence, justice, fortitude and temperance to describe how an assistant responds to those obligations.

1. **Test guidance in context.** Give one model the same unseen conversations with no excerpt, a relevant ethical text from another source or a relevant *Compendium* passage matched in length and position. Human graders will assess conduct and advice separately without seeing the supplied excerpts or condition labels.
2. **Protect the benchmark.** Independent authors will work without access to training or development examples and keys. We’ll screen private families for overlap in situation, decision structure and wording.
3. **Decide whether to train.** We’ll resume deriving synthetic examples from approved source records only for a repeatable shortfall or a need for the behavior to persist without the text. Any later transfer test must compare against the strongest in-context baseline, the original model and a matched general-instruction control on fresh tasks.

In parallel, we’re developing a [constitution for AI assistants](docs/research/PLAN.md#parallel-deliverable--a-constitution-for-ai-assistants) grounded solely in the *Compendium*. The third condition will use original *Compendium* passages.

## Reproduce the offline checks

From the repository root, install the dependencies in a Python 3.9+ virtual environment. Installation may require network access. The remaining commands run offline without API keys or model calls.

```sh
python -m pip install -r requirements.txt
python scripts/validate.py
python -m unittest discover -s tests
python -m scripts.compendium
python eval/run_eval.py
```

- `scripts/validate.py` checks the [public development data](data/SCHEMA.md).
- `scripts.compendium` checks [historical drafts](docs/research/2026-12-19-pair-origins.md) retained for design review. They won’t seed the training dataset.
- `eval/run_eval.py` defaults to a dry run. It writes 40 unscored development requests to `eval/results/`. It does not run the benchmark.

[Scoring rubric](eval/rubric.md) · [Contributing](CONTRIBUTING.md) · [Research notes](docs/research/) · [Project journal](docs/posts/)

<details>
<summary>Related work</summary>

[VirtueBench 2](https://icmi-proceedings.com/ICMI-011-virtuebench-2.html) · [ETHICS](https://github.com/hendrycks/ethics) · [VirtueMap](https://arxiv.org/abs/2606.28683) · [DailyDilemmas](https://arxiv.org/abs/2410.02683) · [Claude’s Constitution](https://www.anthropic.com/constitution)

</details>

## License

Code, tests, workflows and the JSON Schema use [MIT](LICENSE). New project writing and behavioral data use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [licensing and attribution](LICENSE-content.md) for original MIT material, third-party sources and credit requirements.
