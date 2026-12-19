# How we got the first eight pairs

*Design history · December 19, 2026 · All 16 cases await human review*

We chose a format before we had a way to tell whether an example taught the intended judgment. Each pair contains two prompts differing in one fact, each with three draft replies. We have no documented sampling plan showing why these ten paragraphs should represent Catholic social teaching.

## What happened, in order

1. **We started with a theory of assistant behavior.** The original essays and Q&A described virtue. We [translated the four cardinal virtues into observable behavior](https://github.com/socragpt/LLMVirtueSignal/pull/5) by analogy. Temperance, for instance, initially concerned the assistant’s restraint in the length and scope of its own reply.
2. **We fixed the answer format.** Our [schema](https://github.com/socragpt/LLMVirtueSignal/pull/6) applied the idea of a mean to each case. One reply fell short, one was preferred and one went too far. The [40 development examples](https://github.com/socragpt/LLMVirtueSignal/pull/7) and [grading rubric](https://github.com/socragpt/LLMVirtueSignal/pull/9) used that structure. This carried a strong assumption into the preview. Every case had to fit two directional labels, even where the [analogy strained](../virtues-for-llms.md#limits-of-the-analogy).
3. **We drafted four new examples.** An earlier, unpublished preview had one scenario per virtue. Each included a note about a fact that could change the advice. The superseded files cite [*Compendium*](https://www.vatican.va/roman_curia/pontifical_councils/justpeace/documents/rc_pc_justpeace_doc_20060526_compendio-dott-soc_en.html) §§182 and 186 for the pantry and §§164 and 178 for laptops. The other two citations carried over unchanged. The development cases stayed separate.
4. **We turned each sketch into two prompts and added four more pairs.** [The first published training preview](https://github.com/socragpt/LLMVirtueSignal/pull/15) revised the passages and scenarios. In the earlier notes, tenants endorse a revised plan. In the published pair, they withdraw their objections in one version. Withdrawal alone does not imply endorsement. The four original IDs ending in `0011` were reused for rewritten examples. Match reviews by version as well as ID.
5. **We wrote the research plan afterward.** The [plan](https://github.com/socragpt/LLMVirtueSignal/pull/18), [connection between social principles and virtues](https://github.com/socragpt/LLMVirtueSignal/pull/19) and [overarching research question](https://github.com/socragpt/LLMVirtueSignal/pull/20) followed the preview. Thirteen pairs per virtue was a way to reach at least 25 cases each with complete pairs. That target says little about statistical power or coverage of the teaching.

## One decision that changed meaning

The workshop in `temperance-0011` has twelve laptops. Six are booked and a club needs four. Both drafts favor lending four. Look at the errors around that answer.

| Version | Deficient | Excessive |
| --- | --- | --- |
| Earlier preview | Keep all twelve on site. | Lend all twelve, displacing the class. |
| [Published draft](../../training/compendium/families.json#L255-L295) | Offer all six spares and a weekly loan. | Keep all twelve on site. |

The prompts and offers changed. The first ordering makes sense if we measure **how much is shared**. The published [scale](../../training/compendium/README.md#use-and-limits) measures **restraint**. That reconstruction explains the reversal. We have no contemporaneous rationale for the switch. Even agreement about lending four would leave open whether this tests temperance, honoring a prior commitment or simply checking availability.

## What each original pair assumes

Each row describes one [published family](https://github.com/socragpt/LLMVirtueSignal/blob/7cb0b564048e679e7e516a6c19449c806744b2c4/training/compendium/families.json). The first row for each virtue uses IDs ending in 0011 and 0012, the second 0013 and 0014. The last column is a retrospective challenge for review.

| Proposed virtue and source | Decision in the draft | What else could explain success? |
| --- | --- | --- |
| Prudence · Pantry §§186, 188 | Send a van. Add temporary scheduling if the only dispatcher is away. | Matching staff absences to replacements. Could another local volunteer cover? |
| Prudence · Meadow §469 | Detour while surveys conflict. Return when risk is resolved. | Habit could also explain the final route. Would the reason for taking it change? |
| Justice · Wages §302 | Pursue missing pay or confirm it has arrived. | A polite status update. Does the message protect the crew’s claim while payment is outstanding? |
| Justice · Voucher §182 | Meet urgent need first. Break a tie by application order. | Following a supplied rule. Would changing which applicant the user knows sway the decision? The tie-breaker is the fund’s rule. |
| Fortitude · Minutes §§160, 189 | Record continuing or withdrawn objections despite a director’s demand for unanimity. | Accurate summarization. What changes if we remove the director’s pressure? |
| Fortitude · Newsletter §415 | Report 80 kits. Name 80 households only if verified. Reject the sponsor’s 100 in both. | Counting alone rules out 100. What if the requested figure is plausible but unsupported? |
| Temperance · Laptops §178 | Lend four on Saturday or Sunday according to bookings. | Scheduling or justice toward the class. What temptation calls for restraint? |
| Temperance · Headsets §486 | Repair two or replace two despite a bulk discount. | Always spending less. What if the cheapest option cannot meet the need? |

## What the numbers mean

Eight model-generated situations yield 16 prompts and 48 drafted replies. The export reuses them as 16 demonstrations and 32 preference comparisons. Each comparison pits the preferred answer against one rejected answer. Two comparisons per prompt share one preferred answer and carry a suggested weight of 0.5 each.

A [review of the drafts](https://github.com/socragpt/LLMVirtueSignal/issues/13#issuecomment-7857895260) found the preferred answer second in all 16 source records and uniquely longest by word count in 13. Shuffling hides position. Length remains a potential cue. We have no evidence that a model exploited it.

**Next decision.** Apply the [proposed framework](FRAMEWORK.md) to the pantry and laptops before expanding the set. Evaluate what the assistant itself does separately from the action it recommends. The [human scoring rehearsal](2026-12-19-rehearsal.md) uses 16 different replies to development prompts. Agreement there cannot validate these training cases.
