# Can the Catholic tradition of virtue ethics and social teaching provide a practical framework for improving AI judgment?

*VirtueSignal · Research synopsis*

VirtueSignal studies how an AI assistant’s advice reflects prudence, justice, fortitude and temperance. The [*Compendium of the Social Doctrine of the Church*](https://www.vatican.va/roman_curia/pontifical_councils/justpeace/documents/rc_pc_justpeace_doc_20060526_compendio-dott-soc_en.html) grounds our training examples in four social principles (§160) — human dignity, the common good, subsidiarity and solidarity. **The principles help us see what we owe one another. The [cardinal virtues](https://www.vatican.va/content/catechism/en/part_three/section_one/chapter_one/article_7/i_the_human_virtues.html) are habits that help us act on those obligations.**

When a food pantry loses its van, solidarity calls for helping families keep receiving food. Subsidiarity calls for leaving the pantry in charge of work it can still do. We chose prudence for this pair of cases because the right help depends on the facts. Is lending a van enough, or does the pantry also need help scheduling deliveries?

We’ll compare current assistants on a separate benchmark. On the same unfamiliar tasks, can a model trained on our examples outperform both its original version and a copy trained on general instructions with the same token budget? A gain would tell us about the dataset as a whole. We’d need another comparison to isolate the contribution of the Catholic sources.

The [grading pilot](PILOT.md) examined seven replies. The first [16 training cases](../../training/compendium/) await human review. We have yet to fine-tune a model or measure transfer.

[Read the research plan](PLAN.md)
