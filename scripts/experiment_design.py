# scripts/experiment_design.py

import pathlib
import yaml
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROMPTS = ROOT / "prompts"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def load_base_data():
    # small hard-coded block built from anon_player_stats.csv
    return (
        "Player statistics for Season 2024:\n"
        "- Player A: 45 goals, 30 assists\n"
        "- Player B: 40 goals, 35 assists\n"
        "- Player C: 38 goals, 32 assists\n"
    )

def main():
    with open(PROMPTS / "hypotheses.yaml") as f:
        config = yaml.safe_load(f)

    player_block = load_base_data()

    rows = []
    pid = 1

    for hyp in config["hypotheses"]:
        hid = hyp["id"]
        for cond in hyp["conditions"]:
            template_path = PROMPTS / f"{cond}.txt"
            text = template_path.read_text().strip()
            prompt_text = text.format(player_block=player_block)

            rows.append(
                dict(
                    prompt_id=f"P{pid:03d}",
                    hypothesis_id=hid,
                    condition=cond,
                    prompt_text=prompt_text,
                )
            )
            pid += 1

    df = pd.DataFrame(rows)
    df.to_csv(OUT / "prompt_manifest.csv", index=False)
    print("Wrote", len(df), "prompt rows to outputs/prompt_manifest.csv")

if __name__ == "__main__":
    main()