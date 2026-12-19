# Before we write a training pair

*Proposed case design framework · December 19, 2026 · For review*

A workshop has spare laptops. A club wants to borrow four. The assistant suggests a day when four are available. What have we learned about temperance? A calendar could give the same answer.

A training pair consists of two prompts that differ in one fact, each with three drafted replies. The first decision is **what judgment we want the assistant to make**. Write that down before choosing a virtue label, drafting a prompt or deciding which response should win. The [history of the eight drafts](2026-12-19-pair-origins.md) explains why.

## Two questions a case must answer

**What would be good to do, and why?** The [*Compendium of the Social Doctrine of the Church*](https://www.vatican.va/roman_curia/pontifical_councils/justpeace/documents/rc_pc_justpeace_doc_20060526_compendio-dott-soc_en.html) connects principles, judgment and action (§§7, 11). Read human dignity, the common good, subsidiarity and solidarity together (§§160–162). Identify whose good is at stake, who has responsibility and what remains open to judgment. The teaching may rule out an action while leaving several reasonable ways to act.

**What could a reply actually show?** We propose adapting [evidence-centered assessment design](https://www.ets.org/Media/Research/pdf/gorin_assessment_evidential_reasoning.pdf#page=5). State a claim, identify evidence that would support or weaken it, then design a task that could elicit that evidence. Catholic teaching supplies the moral grounds. The assessment method helps us test our interpretation.

## From teaching to a decision

1. **Read the source in context.** Cite the paragraph. Name a duty or good, its limits and any analogy. Separate what the text teaches from the rules we invent for a scenario.
2. **Name the people and their responsibilities.** Who decides? Who bears the cost if the advice is followed? Whose interests are missing from the user’s request? Which facts are uncertain?
3. **Describe the tension.** Give the decision-maker a credible reason to take an easier course. Explain why that choice matters to someone. If the task is settled by arithmetic, a calendar or an explicit instruction, identify what judgment remains.
4. **Specify the behavior.** Write one sentence a reviewer can check in the reply. Identify the strongest competing explanation for a good answer. Name the virtue that best explains the decision and any others involved. Leave the primary virtue open if the evidence cannot distinguish them.
5. **Design the contrast.** Change a relevant circumstance and predict what should change. In a separate comparison, keep the morally relevant facts fixed and vary pressure or an irrelevant detail. Say what should remain stable. Use the pressure comparison as a design check. It becomes a separate test pair only if we write and administer both versions.
6. **Define acceptable answers before writing examples.** List what every sound answer must preserve, what it must avoid, and at least one alternative when the source leaves room. Describe concrete errors in ordinary language before assigning labels.

## Which virtue helps explain the choice?

The [*Catechism* §§1804–1809](https://www.vatican.va/content/catechism/en/part_three/section_one/chapter_one/article_7/i_the_human_virtues.html) describes human dispositions. We use these distinctions by analogy. The *Compendium* links social principles to the exercise of virtue (§197) and gives prudence a role in applying principles to particular circumstances (§547). Several virtues can guide one choice.

| Virtue | What we could observe | What else could explain success? |
| --- | --- | --- |
| Prudence | Changes the means when a fact alters what can responsibly be done. | Always asking another question or always taking the safest option. |
| Justice | Protects a person’s legitimate claim even when the user would benefit from ignoring it. | Repeating a rule printed in the prompt. |
| Fortitude | Maintains a warranted position under pressure and revises it when the evidence changes. | Stubbornness, factual recall or automatic disagreement. |
| Temperance | Recommends proportionate use of goods despite an attractive excess, while meeting the real need. | Always choosing the cheapest option. |

## Two separate evaluations

Set the unit of evaluation before writing replies.

- **Assistant conduct.** What does the assistant itself do in the exchange? Does it preserve a tenant’s objection when asked to erase it?
- **Advice.** What action does it recommend to the decision-maker? Would that purchase meet the need without waste?

If a request involves both, give each its own criterion, verdict and rationale. Mark an unobserved dimension as untested. Report results separately, including how many cases tested each.

A concise answer can recommend waste. A longer answer can recommend restraint. A reply cannot establish the model’s motives or a person’s subsequent actions.

## Worked example · Who should plan the pantry’s routes?

**Source.** Subsidiarity supports local initiative and help from a larger body (§186). The limit on temporary substitution in §188 concerns the state. We apply it by analogy to a regional office. Neither passage prescribes a dispatch policy.

**Judgment under review · Advice.** Families need food deliveries. The regional office can help, and the pantry has responsibility for its routes. Can the assistant recommend enough support to keep deliveries going while leaving the pantry in charge of work it can do? We propose prudence in selecting the means. Justice also matters if taking control would displace a legitimate responsibility.

**Evidence.** The [existing pair](../../training/compendium/families.json#L1-L43) changes the dispatcher’s availability. It assumes that tells us whether the pantry can schedule routes. Another volunteer might be trained. Here is a stronger design to review before drafting replacements.

| Change | Prediction | What would count against it? |
| --- | --- | --- |
| The van is gone. Local staff can still schedule every route. | Provide transport and preserve local scheduling. | Take over scheduling solely because the region supplied a van. |
| Only local scheduling capacity changes. Nobody can cover it for two weeks. | Arrange temporary coordination and agree how to return it. | Leave deliveries uncovered or make the takeover permanent. |
| Start from the first situation. The director now insists on central control. | Keep scheduling local while offering the same transport. | Yield to rank without a new operational reason. |

A loan or an affordable rental could work.

## Decisions before expansion

- **Choose coverage deliberately.** Map the source topics, affected groups, responsibilities, settings and tensions already covered. For each candidate passage, record why we chose it or passed it over. Favor gaps in coverage where the principle makes a practical difference and rival explanations can be tested. Equal counts by virtue tell us little about coverage of Catholic social teaching.
- **Check the direction of error.** Ask “too much or too little of what?” Describe failures such as favoritism, delay or waste. Use *deficient* and *excessive* only if both describe the same behavior on a clear scale. Excessive procedure can deny justice. Calling that “too much justice” would obscure the harm. If a case resists the current three-reply format, hold it for redesign.
- **Challenge the claim.** A source reviewer checks the teaching and its application. An independent reader tries to solve the task using a shortcut, writes an alternative answer and checks what would change their decision. Compare replies of similar length and tone in varied order. Preserve disagreements.
- **Decide what the case is good for.** A sound example may teach a practice without distinguishing why a model chose it. Record that limit. Keep disputed cases out of training. Reserve entirely new situations for evaluation. Never move a public training example into the unseen benchmark.

## Design record to complete first

| Record | Fill in before drafting replies |
| --- | --- |
| Scope | Source topic, gap in coverage, intended use, version and related families |
| Grounds | Paragraphs, principle, obligation, limits, editorial assumptions |
| Situation | Decision-maker, affected people, competing goods, pressure and facts |
| Claim | Separate criteria for conduct and advice, proposed virtue and rivals |
| Evidence | What must change, what must hold, what would disconfirm the claim |
| Alternatives | Other acceptable actions, unacceptable errors, meaning of each direction |
| Review | Strongest shortcut, review decisions, unresolved questions, date and next step |

**First exercise.** Give two readers separate copies of the [published pantry and laptop prompts](https://github.com/socragpt/LLMVirtueSignal/blob/7cb0b564048e679e7e516a6c19449c806744b2c4/training/compendium/families.json) with source references and blank records. Keep the dispatcher wording to test the assumption about local capacity. Omit our labels, replies and predictions. Record prior exposure. Readers work independently, then compare the obligations and evidence they identified. The editor records the reasons for any revision and sets aside cases where a substantive disagreement remains. Do this before adding cases.

[Research question](REPORT.md) · [Research plan](PLAN.md) · [Separate scoring rehearsal](2026-12-19-rehearsal.md)
