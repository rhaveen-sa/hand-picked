# Hand Picked

**Local first. Cloud when it is better.**

Your own hand-made choices are the right answers. Hand Picked scores local models on them, improves the best one with a harness, and picks the winner. It says honestly when the cloud is better.

Built at Local Hack Berlin (AMD x Copernicus), 2026-12-11.

## The idea
- AMD GAIA's Hardware Advisor picks a model by RAM. Hand Picked picks a model by measured results on your own data.
- Demo job: "sort my tabs and downloads". The right answers are how the user already sorted them.
- Flow on one screen: hardware check, score 2 local models, add a harness (few-shot, JSON format, one retry), score again, compare score, speed and RAM, then pick a winner or say "no, use the cloud".

## Folders
| Folder | What |
|---|---|
| `app/` | The one-screen web app. `app/data/` has the demo data. |
| `agent/` | Scorer, harness and hardware check. |
| `model/` | Model setup notes and the distil labs kit (custom model, roadmap). |
| `docs/` | Handover, lessons, results. |

## Data
- `app/data/fewshot.jsonl`: 10 neutral example rows for the harness.
- `app/data/task_description.txt`: the sorting rules.
- `app/data/cloud_reference.json`: cloud model scores on the same test rows (measured 2026-12-10, no new cloud call).
- `app/data/test.jsonl`: 48 test rows. Not in the repo yet (private until checked).

## Status
Work in progress. See the open issues and `docs/HANDOVER.md`.
