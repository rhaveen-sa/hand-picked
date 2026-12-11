# Product name shortlist

**Decision (Rhaveen, 2026-12-11): Hand Picked.**

Date: 2026-12-11. Tagline stays: "Local first. Cloud when it is better."

Default names we skip: LocalBench, EdgePick, ModelMatch, "Local or Cloud". They are two obvious words put together.

## Shortlist

| Name | Kind | Why it fits | GitHub clash (`gh search repos "<name> in:name"`) |
|---|---|---|---|
| **Hand Picked** (pick) | Plain double meaning | You sorted your tabs by hand. Those picks are the answer key. Then the tool picks the model by hand from your picks. | Low. 78 repos, top one has 14 stars (a gift recommender). No AI model tool. |
| Fitting Room | Try-on frame | You try several models on against your own data and keep the one that fits. The fine-tune step is the tailoring. | Medium. Many AR "virtual fitting room" repos, top 108 stars. Other domain. |
| Homebody | Persona | A model that likes to stay home. Risk: says nothing about the honest cloud result. | Medium. Stanford-TML/homebody, 304 stars, a humanoid robot. Also AI. |
| Stays Here | Plain sentence | Says what the result is: this task stays on your laptop. Risk: same as Homebody, the cloud side is missing. | None. 1 repo, 0 stars. |
| ModelFit (safe default) | Descriptive | Says what it does. It is the name most teams would pick first. | High. modelfit-io has a dataset of which local LLMs fit which hardware. Same space. Do not use. |

## Acronym options (like GAIA)

| Name | Stands for | Why it fits | GitHub clash |
|---|---|---|---|
| **VETO** (acronym pick) | Vet Every Task Offline | It checks each task on your laptop. The answer can be a veto on local, when the cloud is better. | Low. Top repos have 52 and 41 stars, not AI. |
| TALLY | Test All Local LLMs on Your decisions | The most exact meaning: it counts how often each model matches your own picks. | High. davidfowl/tally (1173 stars): "Let agents classify your bank transactions." Same kind of task. |
| ZEST | Zero Egress Scoring Tool | Zest comes from a lemon, so it pairs with AMD Lemonade. Risk: the meaning is about privacy, not about picking a model. "Egress" is a hard word. | Medium. darkmoonight/Zest (487 stars), a task app. Other domain. |
| SORT | Score, Optimize, Rank, Tune | The four real steps: score on your history, improve with the harness, rank, then fine-tune. Sorting is also the demo task. | Very high. A common word. SortableJS has 31k stars. Hard to find. |

## Checked and dropped

- **Understudy.** Good fit (it watches your decisions, then does the task). But understudy-ai/understudy (469 stars, updated 2026-12-07) is an AI agent with the line "An understudy watches. Then performs." Direct clash.
- **Stand-In.** Same idea as Understudy. Two repos with 800+ stars use the name.
- **Ground Truth.** The exact ML term for your right answers. But AWS sells "SageMaker Ground Truth", and many repos use it.

## Recommendation

**Hand Picked.** Your own hand-sorted decisions are the test data, and the tool picks the model from them, so the name says both halves of the product.

Not checked: domains, app stores, trademarks.
