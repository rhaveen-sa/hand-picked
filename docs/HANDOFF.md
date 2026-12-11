# Handoff: Local Hack Berlin (AMD x Copernicus), 2026-12-11

## Goal
Win the hackathon. Build a working local-AI app with a team of 4. It must fit an AMD business case (Ryzen AI PCs for companies). Most work runs on local models. The cloud is allowed now and then (for example a daily feed).

## Event facts
- Brief: an AI app that runs on your own device. AMD suggests Lemonade (local models) and GAIA (agents with tools).
- Hacking 12:00 to 18:00. Demo and judging 18:00 to 19:00.

## Done
- Folders: `agent/`, `app/`, `cloud/`, `model/`, `docs/`. Files: `.gitignore`, `.env.example`.
- `model/distil-kit/`: the distil labs pipeline from FieldProof (configs, scripts, step guide, links to llama.cpp). See its README.
- FieldProof timing: about 30 minutes from seed rows to training start.

## Decisions
- GitHub: public repo, but create and push only when Rhaveen says so. Ask for teammates' usernames first.
- Before a public push: remove or check `model/distil-kit/fieldproof-example/run-log.md` (distil balance and dataset IDs).
- Brainstorm in the old session, build in a clean session.

## Ideas rejected (with reason)
- PII or privacy scanner: crowded, regex and Presidio already do it.
- German typing fixer, Amtsbrief Buddy: no AMD business case, common.
- Agent Guard: SecureClaw (open source, OpenClaw) and NVIDIA NemoClaw already cover agent security.
- Call fraud guard, AI or deepfake detection: detectors are unreliable, the live demo can fail.

## Open: pick one idea
T. Task-first local AI picker (Rhaveen's direction, 2026-12-11, ranked above local-offload for this event).
   - User describes a job in plain words and gives 3 sample inputs. No model names shown.
   - A small local router model (prompted first; distil fine-tune only as a stretch) maps the job to a task type and 2 to 3 candidate models that fit the chip and RAM.
   - Feasibility is tested, not guessed: run the candidates on the 3 samples, show results side by side with speed and quality, then install the winner through Lemonade. If no local model is good enough, say so and suggest cloud.
   - Internet: only a daily download of the curated model catalog. Models only from an allowlist with hash checks (supply-chain risk).
   - Business: OEM first-run experience on AI PCs, or a company IT allowlist ("local AI app store").
   - Risks: looks like LM Studio if any model list appears; not verified that Lemonade can pull models by API or runs on the Mac; need an AMD laptop for the NPU demo.
Security rules for any idea (Rhaveen wants a low attack surface): no open network ports, no command execution, read-only inputs, AI only suggests and a human decides, cloud only downloads signed updates and never receives user data.

S. Expert handover (from an antialgorithm seed, ranked first on 2026-12-11): a senior technician talks while repairing; the local model turns speech into a step card, and marks each step by source: manual (with page), expert (with name and date) or unverified tip. It flags tips that contradict the manual. Juniors later ask questions offline. Audio never leaves the laptop, which a works council can accept.
A. (obvious, 'chat with manuals') Offline machine-fault helper for factory floors (OT networks often have no internet). Technician types or photographs an error code; local model answers from the machine manuals and past repair notes, with page citations. Says "not found" instead of guessing.
B. Application pre-check for public offices (for example housing benefit). Finds missing documents and conflicts between form and attachments (FieldProof pattern, new code). Human decides.
C. Receipt sorter for tax advisors (professional secrecy). Crowded: DATEV and Candis.
0. Office mesh (new, from research on past winners): pool the team's laptops into one local AI cluster. A router spreads requests over each laptop's llama-server or Lemonade (OpenAI API). Live dashboard shows each laptop's load and tokens per second. Stretch: split one big model with llama.cpp RPC (`ggml-rpc-server` is in llama-bin). Risk: venue Wi-Fi.
1. local-offload for AMD (Rhaveen's favourite): "the cloud model thinks, the AMD laptop does the rest". Source project: `/Users/rhaveen/Claude Code/local-offload`.
   - Build today: local commit and PR text writer (ready-made small model on Lemonade, no training), local code search (embedding model), and a live meter that reads Claude Code session logs and shows tokens moved to local.
   - Risks: project existed before the event (ask organizers, build only new parts today). The `reduce` model failed (teacher 0.60 and 0.55 vs 0.85 target). The 9.6% and 16% numbers come from one developer's logs. Prompt caching makes re-sent context cheaper, so say tokens, and check the cost claim.
2. NIS2 watchdog for small companies (security, always on, daily threat feed).
3. Offline IT fixer (works when the network is the broken thing).

## Exact next step
Pick the idea, then write the task description and 5 seed rows in `model/seed/`, following `model/distil-kit/fieldproof-example/`.

## DECISION CANDIDATE: option T, MVP (written 14:19, demo 17:00, per Rhaveen)

### Checked facts
- Lemonade API (lemonade-server.ai/docs): `POST /v1/pull` installs a model, `/v1/models`, OpenAI `/v1/chat/completions`, `/v1/embeddings`, `/v1/classify`, whisper.cpp for `/v1/audio/transcriptions`. CLI has `pull`, `load`, `unload`, `list`. About 292 models in the catalog.
- Not checked: a hardware or system-info endpoint, Lemonade on macOS, NPU on the team's laptops.
- DreamServer (dreamserver.ai): one command installs a full local AI stack. Stack-first. It does not test models on the user's own data.

### Pitch line
"DreamServer and LM Studio install models. We prove a model works for your task, on your data, before you install it, and we tell you honestly when local is not enough."

### MVP flow (one screen)
1. Describe the job in plain words.
2. Paste 3 real examples.
3. Read-only hardware check (chip, RAM, NPU yes or no).
4. Router picks 2 candidates from a curated catalog JSON.
5. Run both on the 3 examples. Show outputs side by side with measured speed, RAM, NPU or CPU.
6. User clicks the better output. Auto checks only where a task has one (valid JSON for extraction).
7. "Ready, runs offline" badge. Or the honest no: "local is not good enough, use cloud, or make a custom model".
8. "Make a custom model" exports a distil-ready package (task description + 3 examples as seed rows). Upload only with consent. Proof the pipeline works: FieldProof (earlier project) 0.7% to 89.6%.

### Jobs for the demo (one persona: a small doctor's practice; all sample data made up)
1. Privacy: doctor's letter to a plain-language summary for the patient (health data, GDPR special category, medical secrecy).
2. Volume (tokens): practice inbox triage, label each email as appointment, prescription, invoice, spam (hundreds a day, simple).
3. Volume + privacy: invoice or lab form to JSON fields (sender, date, amount, IBAN present yes or no).
4. Honest no: "does this treatment contract clause comply with the law?" Needs legal reasoning; app says local is not good enough, use cloud with masked text or a human.
- No PDF Q&A (needs a second system).

### Demo risks
- Pre-pull all candidates before the demo. "Install" activates a cached model. No live downloads on venue Wi-Fi.
- Small candidates only, warmed up before the demo.

### Team split
- P1: router + catalog JSON.
- P2: test runner against the OpenAI-compatible endpoint.
- P3: UI.
- P4: model pre-pulls, pitch, business case.

### Timeline
- 14:30 to 14:50: repo, stack, catalog, pre-pulls start.
- 14:50 to 16:00: build.
- 16:00 to 16:30: end-to-end test with Wi-Fi off, fix.
- 16:30 to 17:00: freeze, rehearse the demo twice.

### First steps in the clean session
1. Public repo: only on Rhaveen's go, with teammates' GitHub usernames. Remove `model/distil-kit/fieldproof-example/run-log.md` before the first push.
2. Ask: who has a Ryzen AI laptop, and is it Windows? Ask organizers for the judging criteria.

### Overlap with AMD tools (checked 2026-12-11)
- GAIA already has a "Hardware Advisor" agent: `get_hardware_info()` (via Lemonade `/system-info`), `list_available_models()`, `recommend_models()` with a 70% RAM rule. So "pick a model for your hardware" is NOT new.
- Lemonade has a model manager, `/system-info`, model aliases with failover, and can route to cloud providers.
- NPU needs Ryzen AI 300/400/Max (XDNA2). NPU or hybrid runs on Windows; Linux via FastFlowLM. Not on a Mac.
- Our only real difference: pick by results on the user's own examples (not by RAM), plain-language jobs, honest no plus custom-model path.
- Framing: build it as an extension of GAIA's Hardware Advisor ("GAIA picks by RAM, we pick by your results"), not as a rival.

### Update: harness + Bürgeramt use case (Rhaveen's input)
- Core loop: user gives 5 examples WITH the right answer -> app scores each candidate model automatically -> "harness" step (prompt from the examples, few-shot, JSON schema, validator, one retry) -> score again -> pick the best model+harness. Show the score jump raw vs harnessed. Fine-tune (distil) only as the next step when the harness is not enough.
- Main demo use case: Bürgeramt document pre-check. Requirements list for one appointment (for example registering an address) vs the user's documents. Output per item: present / missing / does not match, with the reason. Verifiable, so it can be scored.
- Multimodal (photo of a document -> text with a vision model, then the check) only if a vision model runs by 15:45. Otherwise use text versions of the documents. Use official specimen documents ("Mustermann"), never real IDs.
- Cost screen: tasks per day x tokens x cloud price vs extra laptop cost. Fill in real prices, do not invent them.
- Name "Local First": generic term (Ink & Switch "local-first software", 2019), hard to search or protect. Fine as a tagline; a team decision.

### Update 15:15
- Demo laptop: team has an AMD laptop with Ubuntu. NPU on Linux needs FastFlowLM via Lemonade and a Ryzen AI 300/400/Max (XDNA2) chip. Check the chip and run one model on the NPU first.
- Harness: keep a minimal one in the demo (few-shot from examples + JSON format). Fine-tuning on the user's own data is the roadmap slide.
- Key insight: the user's own past decisions (how they filed emails, sorted receipts, which applications were complete) are free right answers. They score models without manual labels and are training data for a custom model later. That data is private, so it must stay local.
- Name candidate: "Probezeit" (German trial period before a job is permanent). Not checked for existing products or domains.
- Lessons from earlier projects: `docs/LESSONS.md`.

### Consumer use cases where local wins on merit (not only privacy)
Rule: local must win on a real reason (full personal context, no upload, no per-call cost, latency, offline) AND show it with a score on the user's own history.
- Receipt sorting for the tax return: last year's categories are the right answers. Hundreds of items, no upload. (recommended demo, text versions of receipts)
- Email folder sorting: existing folders are the right answers. Pure text, fastest to build.
- Autocomplete or reply drafts in your own style: your sent messages are the right answers; needs per-keystroke speed.
- Photo library cleanup (receipts, screenshots, duplicates): existing albums are the right answers. Needs a vision model, so higher risk.
- Honest part: on general reasoning the cloud wins. The app must say so when the score shows it.

### Update 15:20: ready data found (recommended demo)
- `/Users/rhaveen/Claude Code/local-offload/data/organize-distil/`: Rhaveen's own tab and download sorting decisions. `test.jsonl` = 60 real (scrubbed) rows, `train.jsonl` = 236 rows. Input: app, title, host, allowed groups. Output JSON: action (finish, learn, reference, archive, quarantine_candidate) + group.
- This is the Probezeit demo: "sort my tabs and downloads", scored against my own past decisions. No made-up data needed. Backups: email folders, notes, receipts.
- Before any public use (repo, video, slides): check the 60 rows for personal titles and remove them.
- Deck style to reuse: `/Users/rhaveen/Claude Code/12_family_shopper_agent/pitch/` (`pitch.md` -> `build_html.py` -> `pitch.html`, plus `pitch_script_2min.md`).

### Name decided (15:35)
- Product name: **Hand Picked** (working name, Rhaveen chose it). Tagline: "Local first. Cloud when it is better." Probezeit is dropped. Shortlist: `docs/NAMES.md`.
