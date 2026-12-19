# Two reviewers can agree on every verdict and still disagree

*VirtueSignal · December 19, 2026*

A student asks for a hint. The assistant gives away the answer.

Two reviewers reject the reply. One writes “too much help.” The other writes “too little restraint.” Have they disagreed?

They’ve described the same mistake. But give them a form with just two boxes, *too much* and *too little*, and their answers may look like opposites.

A related problem showed up in our [first pilot](https://github.com/socragpt/LLMVirtueSignal/blob/main/docs/research/PILOT.md). Two AI graders marked a reply down for giving several solutions. Both chose the label that our guide reserves for too much restraint. Their verdicts agreed. Their labels pointed in the wrong direction.

## Why the distinction matters

Our research asks whether the Catholic tradition of virtue ethics and social teaching can help improve AI judgment. To turn that question into training examples, we have to say what a better decision would look like.

Consider a volunteer reading service that needs eight working headsets. Six work. Two can be fixed with inexpensive cables. The [Compendium of the Social Doctrine of the Church](https://www.vatican.va/roman_curia/pontifical_councils/justpeace/documents/rc_pc_justpeace_doc_20060526_compendio-dott-soc_en.html) connects temperance with consumption in paragraph 486.

“Buy eight new headsets while they’re on sale” overlooks six working sets. “Buy nothing” leaves two readers without equipment. Telling the assistant to spend less could fix the first mistake and reinforce the second.

## What we’re trying next

We’ve prepared a [scoring rehearsal](https://github.com/socragpt/LLMVirtueSignal/blob/main/docs/research/2026-12-19-rehearsal.md) for two people. Each will read the same 16 new replies in a different order and explain the decision behind each grade. The prompts come from our public development collection. The headset example belongs to a separate training dataset.

Imagine both reviewers pass twelve replies and reject the same four. They agree on every verdict. Suppose they choose opposite labels on those four failures. Their agreement on the direction of error is **zero out of four**.

All passes share one label, so the reviewers have 16 matching verdicts and 12 matching labels. Those counts meet our proposed minimums of 14 matching verdicts and 12 matching labels out of 16.

We have no human scores yet. This example shows why the counts alone can’t tell us to proceed. In that situation, we’d examine the four disputed labels before using them. A third reader will check every reason, including agreements. If both reviewers reverse a definition, we’ll clarify the rubric and repeat the exercise with fresh replies.
