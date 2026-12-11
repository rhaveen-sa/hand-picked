# distil kit (copied from FieldProof, 2026-12-11)

Use this kit to train a small local model fast. FieldProof is only an example. Do not reuse its task.

## What is here
- `fieldproof-example/`: config files, task description, 5 training rows and the full run log.
- `scripts/launch_commands.sh`: the order of distil CLI steps.
- `scripts/merge_lora.py`: merges the distil LoRA adapter into the base model.
- `llama-bin/` (link): llama.cpp b12835 for macOS arm64 (`llama-server`, `llama-quantize`, `llama-cli`).
- `llama.cpp-src/` (link): source with `convert_hf_to_gguf.py`.

## Steps (from the FieldProof run)
1. Write `job_description.json`, `config.yaml` and 3 to 5 seed rows in `train.jsonl`.
2. `distil dataset create --data <folder>`
3. `distil dataset generate-synthetic-data-test <ROOT_ID> --dry-run`, then without `--dry-run`.
4. `distil teacher-evaluation create <TEST_ID>`
5. `distil dataset generate-synthetic-data-train <TEST_ID> --smoke`, check rows, then the full run.
6. `distil slm create <TRAIN_ID> --config-override base.student_model_name=Qwen3.5-0.8B`
7. Download the model, then: `python scripts/merge_lora.py <model-dir> <merged-dir>`
8. `python llama.cpp-src/convert_hf_to_gguf.py <merged-dir> --outtype f16`
9. `llama-bin/llama-quantize <f16.gguf> <q8_0.gguf> Q8_0`
10. `llama-bin/llama-server -m <q8_0.gguf> --port 8080` (OpenAI-compatible API)

## Timing from FieldProof (2026-11-28)
- Seed upload 20:15, test set 20:17, teacher eval 20:23, train data 20:30, training start 20:42.
- About 30 minutes from seed to training start. Training then runs in the cloud.
- Watch out: parallel trainings failed once with `max_launching_jobs_per_user`. Run one training at a time.
