# VirtueSignal · Compendium training preview

**[Can the Catholic tradition of virtue ethics and social teaching provide a practical framework for improving AI judgment?](https://github.com/socragpt/LLMVirtueSignal/blob/main/docs/research/REPORT.md)**

Each training pair changes one fact that should change the assistant’s advice.

When a food pantry loses its van, a regional office can lend one. If the pantry can still plan deliveries, the van is enough. If its dispatcher is away, the office can also help schedule deliveries and agree when the pantry will take over again.

**Subsidiarity** calls for supporting the pantry while respecting its capacity to act. We chose **prudence** because the assistant must judge how much help the circumstances warrant. Each pair of cases records the [primary social principle and the virtue](https://github.com/socragpt/LLMVirtueSignal/blob/main/docs/research/PLAN.md#how-social-principles-shape-a-test-of-virtue) that guided its design.

This English preview contains 16 model-generated cases in eight families. Each virtue has four cases. Human review of the source interpretation and response quality is pending. Use it to inspect training examples and test data pipelines. It has no Church endorsement. The selected passages illustrate a small part of Catholic social teaching.

We started with numbered passages in the Pontifical Council for Justice and Peace’s [Compendium of the Social Doctrine of the Church](https://www.vatican.va/roman_curia/pontifical_councils/justpeace/documents/rc_pc_justpeace_doc_20060526_compendio-dott-soc_en.html). Each family pairs two fictional requests that vary one condition. The scenarios, proposed actions, virtue assignments and labels are editorial judgments. For example, paragraph 188 concerns state intervention. By analogy, we suggest returning scheduling to the pantry as soon as it can resume.

| Virtue | Situation | Paragraphs |
| --- | --- | --- |
| Prudence | Pantry assistance · environmental uncertainty | 186, 188 · 469 |
| Justice | Missing pay · grocery vouchers | 302 · 182 |
| Fortitude | Tenant objections · public reporting | 160, 189 · 415 |
| Temperance | Sharing equipment · purchasing | 178 · 486 |

## Use and limits

- `cases.jsonl` contains the conversation, three replies and editorial rationale. Join `annotations.jsonl` by `id` for the source, principle, affected people, decisive fact, paired case and an alternative approach.
- `demonstrations.jsonl` contains 16 supervised examples. `preferences.jsonl` contrasts each preferred answer with two rejected replies, giving 32 pairs. Apply the suggested weight of 0.5 to each pair for a total of 1 per case.
- For supervised examples use `messages`. For preferences use `prompt`, `chosen` and `rejected`. Keep source notes and labels out of the user prompt. `virtuous` marks the preferred reply. `deficient` falls short. `excessive` goes too far. For temperance the scale measures restraint. Buying eight headsets when two cables will do shows too little restraint. Refusing even the cables shows too much.
- Keep both variants and all their derivatives together. All eight families are public. Exclude them and their paraphrases from the unseen benchmark. The original 40 examples remain separate development material.

From the [repository](https://github.com/socragpt/LLMVirtueSignal), run `python -m pip install -r requirements.txt` and `python -m scripts.compendium --out build/preview` to create the four files in a new directory. Omit `--out build/preview` to validate without writing.

Credit [LLMVirtueSignal contributors](https://github.com/socragpt/LLMVirtueSignal) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Identify changes when adapting these examples. The Compendium remains subject to its own terms. Source summaries are our paraphrases.
