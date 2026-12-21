# VirtueSignal

**Can the Catholic tradition of virtue ethics and social teaching provide a practical framework for improving AI judgment?**

VirtueSignal will test whether training helps AI assistants revise decisions when the evidence warrants it and stand firm when only the pressure changes. We’ll assess the claims and commitments assistants make in their replies separately from the actions they recommend.

**Current status.** Our first task is to select and review passages from Chapter IV of the [*Compendium of the Social Doctrine of the Church*](https://www.vatican.va/roman_curia/pontifical_councils/justpeace/documents/rc_pc_justpeace_doc_20060526_compendio-dott-soc_en.html). We have no validated training dataset or fine-tuning results yet.

[Research plan](docs/research/PLAN.md) · [Synopsis](docs/research/REPORT.md) · [Methods](docs/research/FRAMEWORK.md) · [Reproduce the offline checks](#reproduce-the-offline-checks) · [License](#license)

## Research design

Catholic social teaching helps identify who is affected and what people owe one another. We use prudence, justice, fortitude and temperance to describe how an assistant responds to those obligations.

1. **Synthetic training dataset.** Versioned records will preserve each passage in context and distinguish its teaching from our interpretation. From approved records we’ll derive pairs of prompts that vary one fact. Each pair will cite the source revision and specify what should change in the answer and what should stay constant. We’ll export reviewed replies as demonstrations and preference pairs.
2. **Held-out benchmark.** Independent authors will work from the *Compendium* without access to training examples or answer keys. We’ll screen for overlap in scenarios, decision structure and wording before testing models on unseen tasks.
3. **Transfer experiment.** We’ll fine-tune two copies of one open-weight model with equal token budgets, one on VirtueSignal demonstrations and one on general instructions. We’ll compare both with the original model on the same unseen tasks. Even if the VirtueSignal model outperforms both controls, isolating the contribution of the Catholic sources would require a separate comparison.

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
