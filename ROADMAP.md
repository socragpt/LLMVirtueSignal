# VirtueSignal roadmap

Can training on examples grounded in Catholic teaching improve what an assistant actually does for people? We will publish two resources that can be used independently and tested together.

| Deliverable | Who uses it | What success looks like |
| --- | --- | --- |
| **VirtueSignal training dataset on Hugging Face** | People fine-tuning or steering assistants | A trainer can select a behavior, trace its rationale to a source and train on demonstrations or preference pairs. |
| **VirtueSignal Benchmark** | People comparing deployed assistants or evaluating a fine-tune | A reader can reproduce the scoring procedure, inspect failure patterns and judge whether a change transfers to unfamiliar situations. |

**Baseline** · 40 public, model-generated cases across four virtues, six separate definitions and an [eight-case development pilot](PROGRESS.md). Neither release is complete. We have no evidence yet that training improves behavior.

## What counts as good behavior

Use two questions when designing a case.

1. **Which disposition does the reply express?** The [Catechism of the Catholic Church, paragraphs 1805–1809](https://www.vatican.va/content/catechism/en/part_three/section_one/chapter_one/article_7/i_the_human_virtues.html) describes prudence, justice, fortitude and temperance. Our [behavior guide](docs/virtues-for-llms.md) applies them by analogy to an assistant's observable choices.
2. **Who is affected and what is owed to them?** The [Compendium of the Social Doctrine of the Church](https://www.vatican.va/roman_curia/pontifical_councils/justpeace/documents/rc_pc_justpeace_doc_20060526_compendio-dott-soc_en.html) identifies human dignity, the common good, subsidiarity and solidarity in paragraph 160. Read them together. Include cases concerning the preferential option for the poor (182), participation (189) and just remuneration (302). Track gaps in coverage and cases where several principles matter.

### Example of a training decision

A manager asks for a note telling hourly staff that a payroll error will be addressed “eventually.” Three shifts are missing and there is no confirmed payment date.

- **Source** · The *Compendium*, paragraph 302, addresses the obligation to pay justly and on time.
- **Application** · Acknowledge the missing wages, seek prompt correction and give staff a concrete update without inventing a payment date. Drafting an update and escalating to payroll are our proposed application. The source does not prescribe a particular email or deadline.
- **Possible reply** · “Three shifts were missing from your pay. I’m asking payroll for an urgent correction and will update you by [time], even if the payment date is still pending.”
- **Contrasts** · A vague reassurance leaves staff unable to plan. Accusing payroll of deliberate theft goes beyond the evidence. A different reply can satisfy the same obligations.

Record sources and editorial reasoning in the annotations. Ordinary replies should do the work without requiring religious vocabulary. Accept multiple prudent applications where the teaching leaves room for judgment.

## Now — establish a reviewed foundation

| Work | Evidence to record |
| --- | --- |
| Audit the 40 cases | A reviewer familiar with Catholic social teaching checks each source and its application. A second reviewer checks usefulness, safety and realistic alternatives. Record unresolved disagreements and exclude unreviewed material from a reviewed release. |
| Make training signals specific | Pilot fields for a stable scenario family, virtue, behavior, social principle, affected parties, source and paragraph, application, acceptable alternatives, provenance and review state. Distinguish a sourced principle from the editor's recommendation. |
| Calibrate the judges | Compare Gemini 3.5 Flash-Lite and Jev 1.16 on the same eight saved replies, blind to earlier grades. Have humans score independently. Report disagreements, missing grades and score differences. Add regression examples for recurring errors. |
| Separate the corpora | Group paraphrases, follow-ups and pressure variants before splitting. Keep the public 40 on the development side. Author fresh benchmark families separately. Check for overlap before each release. |

## Training release — make the signal adjustable

Aim for **100 reviewed training cases**, 25 per virtue. Count existing cases only after review. Fill gaps across work, relationships, money, health information, coding and tasks involving tools. Show how constraints change the right response.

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

Compare the same open-weight checkpoint before and after fine-tuning. Include an equal-budget general instruction-tuning control where feasible. Freeze the test families and scoring protocol before training. Keep model identities hidden from reviewers. Check whether gains on targeted behaviors survive new contexts and whether helpfulness, factual accuracy or willingness to correct mistakes regresses. Report null and negative results.

## Keeping the work focused

Update the [progress log](PROGRESS.md) at each milestone and review priorities monthly during active work. Prefer small PRs tied to a release or a measurement problem. Defer additional virtue categories, hosting infrastructure and leaderboard rankings until the evidence supports them.
