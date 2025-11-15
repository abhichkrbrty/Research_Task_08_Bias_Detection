"""
Phase 2: run_experiment

Reads outputs/prompt_manifest.csv and creates a template
outputs/llm_responses.csv where LLM responses can be logged.

In a real setup this script would call GPT-4 / Claude via API.
For this research task we can:
- Either paste responses manually into the CSV.
- Or later plug in actual API calls.
"""

import pandas as pd
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
manifest_path = BASE_DIR / "outputs" / "prompt_manifest.csv"
out_path = BASE_DIR / "outputs" / "llm_responses.csv"


def main() -> None:
    if not manifest_path.exists():
        raise FileNotFoundError(
            f"Prompt manifest not found at {manifest_path}. "
            "Run scripts/experiment_design.py first."
        )

    df = pd.read_csv(manifest_path)
    print(f"Loaded {len(df)} prompts from {manifest_path}")
    print(f"Columns in manifest: {list(df.columns)}")

    rows = []
    now = datetime.utcnow().isoformat()

    for i, (_, row) in enumerate(df.iterrows(), start=1):
        # Use simple sequential run IDs; don't depend on experiment_id existing
        run_id = f"run_{i}"

        rows.append(
            {
                "run_id": run_id,
                "hypothesis_id": row.get("hypothesis_id", ""),
                "condition_id": row.get("condition_id", ""),
                "model_name": "gpt-4",  # or "claude", "gemini", etc.
                "prompt_text": row.get("prompt_text", ""),
                # IMPORTANT: fill this in manually after querying LLMs
                "response_text": "",
                "created_utc": now,
            }
        )

    out_df = pd.DataFrame(rows)
    out_df.to_csv(out_path, index=False)
    print(f"Wrote {len(out_df)} response template rows to {out_path}")
    print("Next: fill response_text using GPT/Claude and save the CSV.")


if __name__ == "__main__":
    main()