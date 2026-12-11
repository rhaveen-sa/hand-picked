"""Merge a Distil Labs PEFT LoRA adapter (including Qwen3.5 VLM text layers) into base weights."""

import json
import sys
from pathlib import Path

import torch
from peft import PeftModel
from transformers import AutoConfig, AutoModelForCausalLM, AutoModelForImageTextToText, AutoTokenizer


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: merge_lora.py <model-dir> <merged-out-dir>")
    model_dir = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    adapter_dir = model_dir / "model-adapter"
    adapter_cfg = json.loads((adapter_dir / "adapter_config.json").read_text(encoding="utf-8"))
    base_name = adapter_cfg["base_model_name_or_path"]

    cfg = AutoConfig.from_pretrained(base_name, trust_remote_code=True)
    archs = getattr(cfg, "architectures", []) or []
    is_vlm = any("ConditionalGeneration" in a or "ForImageTextToText" in a or "Qwen3_5" in a for a in archs)
    loader = AutoModelForImageTextToText if is_vlm else AutoModelForCausalLM
    print(f"Loading base {base_name} with {loader.__name__} (archs={archs})...")
    base_model = loader.from_pretrained(
        base_name,
        torch_dtype=torch.float16,
        device_map="cpu",
        trust_remote_code=True,
    )
    print(f"Applying adapter from {adapter_dir}...")
    peft_model = PeftModel.from_pretrained(base_model, str(adapter_dir))
    merged = peft_model.merge_and_unload()
    out_dir.mkdir(parents=True, exist_ok=True)
    merged.save_pretrained(str(out_dir), safe_serialization=True)
    tok = AutoTokenizer.from_pretrained(str(adapter_dir), trust_remote_code=True)
    tok.save_pretrained(str(out_dir))
    # Also copy config files from base if tokenizer/processor needs them
    print(f"Saved merged HF model to {out_dir}")


if __name__ == "__main__":
    main()
