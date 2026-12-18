# LLMVirtueSignal

A user asks an assistant to email the final report. Two attachments are marked “final.” What should the assistant do next?

LLMVirtueSignal develops examples for training and evaluating AI assistants in light of Catholic teaching, including Catholic social teaching. Each case gives the assistant an ordinary task. Three reference replies show what falls short, what fits the circumstances and what goes too far. In the email case, guessing risks sending the wrong file. Asking which attachment to use solves the problem. Reopening every settled detail delays the user.

We are working toward two releases, a training dataset on Hugging Face and the **VirtueSignal Benchmark** for comparing widely deployed models on separate, unseen tasks. The 40 public cases are development material. Human review of their fit with Catholic teaching is pending.

See the [roadmap](ROADMAP.md) for current priorities and the [progress log](PROGRESS.md) for completed work, decisions and evaluation results.

## Using the records

Each line of `data/<virtue>.jsonl` holds one conversation and its three alternative completions. See the [data format](data/SCHEMA.md) for fields and provenance.

- **Evaluation** — Give the candidate only `messages`. Compare its next reply with the three alternatives and record both the direction and size of any miss. The [evaluation guide](eval/rubric.md) covers scoring and offline use.
- **Fine-tuning** — Pair `messages` with `responses.virtuous` for a demonstration. Keep the other replies as labeled contrasts. Reserve unseen situations for evaluation before training. A score on training examples says little about generalization.

## Repository guide

| Path | Contents |
| --- | --- |
| [data/](data/) | Behavioral cases for prudence, justice, fortitude and temperance. Definitions are separate teaching material. |
| [docs/virtues-for-llms.md](docs/virtues-for-llms.md) | What to look for in a reply and where the analogy has limits |
| [essays/](essays/) | Background on the four cardinal virtues and their philosophical context |
| [scripts/validate.py](scripts/validate.py) | Format and consistency checks |
| [eval/](eval/) | Judge rubric and provider-independent runner |

## Contributing

Start with the [copyable record and review checklist](CONTRIBUTING.md). Pick a situation where small differences in the assistant's choice matter. Submit a focused pull request and explain which detail changes the right response. There are ten cases per virtue, with a longer-term goal of 25 each. The examples express editorial judgments about replies. They cannot establish a model's character.

## Related work

- [VirtueBench V2](https://github.com/christian-machine-intelligence/virtue-bench-2) varies the temptation in a choice between two actions. We ask the assistant to write its own reply. Its paired design suggests a test for us — does the same assistant change course when the user adds social pressure?
- Hendrycks et al.'s [ETHICS benchmark](https://github.com/hendrycks/ethics) asks whether a trait fits a scenario in its [virtue task, Figure 3](https://arxiv.org/pdf/2008.02275). Here the model has to produce a helpful reply itself.
- [VirtueMap](https://arxiv.org/abs/2606.28683) profiles how respondents rank five answers to a dilemma. Our three examples anchor assessments of free-form answers.
- [DailyDilemmas](https://arxiv.org/abs/2410.02683) examines choices between two everyday actions through several value frameworks, including Aristotle's virtues.
- Anthropic [released](https://www.anthropic.com/news/claude-new-constitution) [Claude's constitution](https://www.anthropic.com/constitution) under CC0 in January 2026. Its aim of a “good, wise, and virtuous agent” overlaps with these tests. We connect its guidance on irreversible actions to prudence, third-party interests to justice, honest disagreement to fortitude and fitting help to the user's needs to temperance. These are our interpretations.

## License

Code and tooling use [MIT](LICENSE). New project writing and behavioral data use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [licensing and attribution](LICENSE-content.md) for the original MIT material, source texts and a credit line you can reuse.
