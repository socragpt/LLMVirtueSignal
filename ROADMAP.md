# Roadmap

Help people test whether an assistant makes a good decision under pressure. The unit of evaluation is one reply in context. The four dimensions are [prudence, justice, fortitude and temperance](docs/virtues-for-llms.md).

**Current priority** · Find out when an automated judge can be trusted. The [first pilot](PROGRESS.md) produced valid grades for eight replies, but a second model review disputed three labels. More automated grades would compound that uncertainty.

## Now — check the judges

| Work | Lead | Evidence needed to move on |
| --- | --- | --- |
| Freeze the pilot | Maintainer | Record the dataset revision, rubric, IDs and saved replies. Keep previous grades hidden from each new judge. |
| Compare independent judges | Evaluation maintainer | Use Gemini 3.5 Flash-Lite and Jev 1.16 on the same eight replies. Record every label, score, missing grade, version and cost. Preserve explanations or probabilities where available. |
| Establish a human reference | Reviewers | Grade all eight independently before seeing model grades. Keep disagreements visible and document the reasoning behind any resolution. |
| Revise the rubric | Maintainer and reviewers | Classify each disagreement as a case ambiguity, rubric gap, judge error or unresolved question. Add a regression example for each recurring error. Rerun changed instructions under a new version. |

Report exact counts of label agreement with human review and absolute score differences. Inspect mistakes in each direction. Eight examples can reveal failure modes. They cannot establish a reliable ranking. If judges miss the same requirement repeatedly, keep those cases under human review.

## Next — review the 40 existing cases

1. Review every [record](data/SCHEMA.md) for realism, safety, distinct alternatives and a rationale grounded in the messages. Preserve its original provenance and track review separately.
2. Inventory subjects, single and multi-turn cases, and decisions involving external actions. Identify gaps such as justified retractions and warranted pauses.
3. Group near-duplicates before defining training and evaluation splits. Keep related variants together. Mark the eight pilot cases as development examples because they informed rubric design.
4. Trial the revised rubric on fresh examples before scaling. Publish a short report with per-virtue counts, score distributions, missing data and examples of unresolved disagreement.

**Milestone** · A reviewer can trace each of the 40 decisions and reproduce the scoring procedure. The report distinguishes model-generated references, automated judgments and human review.

## Later — grow to 100 reviewed cases

Aim for 25 cases per virtue, adding 15 per virtue from the current baseline. Work in small batches chosen from coverage gaps. Pair some situations by changing a single fact that changes the right action. For example, compare a request to delete ambiguous duplicates with a request to remove a confirmed disposable copy.

Before a versioned release, validate all files, check split overlap, document changes to stable IDs and publish a dataset card covering intended uses, licensing, limitations and known training exposure. A public evaluation split may already be familiar to a model.

## How priorities change

Review the [progress log](PROGRESS.md) after each evaluation and at each milestone. During active development, revisit priorities monthly. Promote the next milestone when its dependencies are met. Record what changed, why and what moved back. Dates are review points, not release promises.

Keep the project focused on the four cardinal virtues. Defer additional frameworks, a public leaderboard and dedicated hosting until the evaluation evidence justifies them. Obtain explicit approval for new paid runs and data sharing beyond the agreed scope.
