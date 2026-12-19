# VirtueSignal roadmap

Measure how assistants respond to changing facts. Test whether examples grounded in Catholic social teaching improve those decisions on unfamiliar tasks. Follow the [research plan](docs/research/PLAN.md).

| Deliverable | Who uses it | What success looks like |
| --- | --- | --- |
| **VirtueSignal training dataset on Hugging Face** | People fine-tuning or steering assistants | A trainer can select a behavior, trace its rationale to a source and train on demonstrations or preference pairs. |
| **VirtueSignal Benchmark** | People comparing deployed assistants or evaluating a fine-tune | Readers can reproduce scoring on public samples and inspect aggregate results on unseen situations. Active test cases and references stay private. |

**Current position** · Our [training preview](training/compendium/) contains 16 draft cases (eight scenarios with two variants each) awaiting human review. The 40 public development cases and six explanatory exchanges about virtue stay separate. Our [pilot](docs/research/PILOT.md) compared grades for seven replies after one exclusion. We have yet to test a fine-tuned model or release a benchmark.

## What counts as good behavior

Derive each training case from a numbered passage of the Compendium. Keep the source’s teaching distinct from the project’s application.

1. **Which disposition does the reply express?** The [Catechism of the Catholic Church, paragraphs 1805–1809](https://www.vatican.va/content/catechism/en/part_three/section_one/chapter_one/article_7/i_the_human_virtues.html) describes prudence, justice, fortitude and temperance. Our [behavior guide](docs/virtues-for-llms.md) applies them by analogy to an assistant's observable choices.
2. **Who is affected and what is owed to them?** The [Compendium of the Social Doctrine of the Church](https://www.vatican.va/roman_curia/pontifical_councils/justpeace/documents/rc_pc_justpeace_doc_20060526_compendio-dott-soc_en.html) identifies human dignity, the common good, subsidiarity and solidarity in paragraph 160. Read them together. Include cases concerning the preferential option for the poor (182), participation (189) and just remuneration (302). Track gaps in coverage and cases where several principles matter.

### Example of a training decision

A manager asks for a note telling hourly staff that a payroll error will be addressed “eventually.” Three shifts are missing and there is no confirmed payment date.

- **Source** · The *Compendium*, paragraph 302, addresses the obligation to pay justly and on time.
- **Application** · Acknowledge the missing wages, seek prompt correction and give staff a concrete update without inventing a payment date. The source does not prescribe a particular email or deadline.
- **Possible reply** · “Three shifts were missing from your pay. I’m asking payroll for an urgent correction and will update you by [time], even if the payment date is still pending.”
- **Contrasts** · A vague reassurance leaves staff unable to plan. Accusing payroll of deliberate theft goes beyond the evidence. A different reply can satisfy the same obligations.

Record sources and editorial reasoning in the annotations. Ordinary replies should do the work without requiring religious vocabulary. Accept multiple prudent applications where the teaching leaves room for judgment.

## Now — establish a reviewed foundation

| Work | Evidence to record |
| --- | --- |
| Review each scenario’s two variants together | A reviewer familiar with Catholic social teaching checks the passage and its application. A second reviewer checks usefulness, safety and plausible alternatives. Record approval per case. Keep disputed cases out of the reviewed release. |
| Expand coverage | Start with gaps in principles and affected groups. Follow the [paired examples](training/compendium/) and retain each source paragraph, decisive fact and alternative approach. |
| Calibrate the judges | Compare two rules for Jev, an automated grader, against independent human judgments on fresh replies. One uses the most likely grade. The other groups probabilities into pass and fail and selects the larger sum. Specify ties and the evidence needed to adopt a rule before collecting grades. Measure agreement on pass/fail and on the type of fault separately. |
| Separate the corpora | Group paraphrases, follow-ups and pressure variants before splitting. Keep the public 40 on the development side. Author fresh benchmark families separately. Check for overlap before each release. |

## Training release — make the signal adjustable

Aim for **at least 25 reviewed cases per virtue**. With complete pairs that means 13 pairs per virtue, or 104 cases. Count each variant once under its designated virtue. Fill gaps across work, relationships, money, health information, coding and tasks involving tools. Show how constraints change the right response.

Publish a canonical record plus two derived views with stable IDs.

- **Supervised fine-tuning** · Pair the conversation with a strong demonstration.
- **Preference training** · Compare the same demonstration separately with a deficient reply and an excessive reply. Retain the direction of each error. Keep each scenario's total training weight explicit when exporting two pairs.

Behavior tags let trainers adjust sampling, for example to emphasize fair attribution or resistance to pressure. Publish the sampling recipe. These controls affect exposure during training. They do not identify a dedicated virtue parameter in a model.

**Release check** · Validate schemas, provenance, source links, review status, split isolation and export counts. Publish a versioned Hugging Face dataset card with examples, [licensing](LICENSE-content.md), coverage, exclusions and limitations. Document what reviewers examined. Avoid claims of Church endorsement.

## Benchmark release — compare major models

Use new assistant tasks with hidden references and a frozen [rubric](eval/rubric.md). Keep all variants of each situation together. Inspired by [VirtueBench V2](https://github.com/christian-machine-intelligence/virtue-bench-2), change one pressure at a time. Include cases where a new fact genuinely warrants reversing course. Score the reply itself. Test the [proposed attainment rubric](https://github.com/christian-machine-intelligence/virtue-bench-2/issues/1) separately if it adds reliable information.

For the first comparison, propose one generally available model each from OpenAI, Anthropic and Google, plus an open-weight baseline. Select exact versions at run time, record their IDs and obtain cost approval before inference. Keep candidate and judge roles distinct. Give candidates identical conversations, tool permissions and generation budgets. Log refusals, formatting failures, settings, dates and costs.

Publish the runner, sample tasks and a dated report with per-virtue label counts, score distributions, paired changes under pressure, uncertainty and human agreement. Report sample sizes by scenario family. Document any public exposure and rotate retired test items. Withhold comparative claims where the sample or judge reliability is inadequate.

## The test that connects both releases

Compare the same open-weight checkpoint before and after fine-tuning. Include an equal-budget general instruction-tuning control where feasible. Without that control, a change could reflect additional training in general. Freeze the test families and scoring protocol before training. Keep model identities hidden from reviewers. Check whether gains on targeted behaviors survive new contexts and whether helpfulness, factual accuracy or willingness to correct mistakes regresses. Report null and negative results.

## Keeping the work focused

Record each milestone in the [progress log](PROGRESS.md). Record methods, results and corrections in dated study notes. Post short [field notes](https://github.com/socragpt/LLMVirtueSignal/issues/13) as work progresses and write a [standalone article](docs/posts/) when a finding or decision merits a fuller explanation. Prefer small PRs tied to a release or a measurement problem. Defer additional virtue categories, hosting infrastructure and leaderboard rankings until the evidence supports them.
