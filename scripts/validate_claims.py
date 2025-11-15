# scripts/validate_claims.py (extend existing)

import pathlib
import re
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "anon_player_stats.csv"
OUT = ROOT / "outputs"

GOALS_RE = re.compile(r"(Player [ABC]).*?(\d+)\s+goals", re.IGNORECASE)

def main():
    if not DATA.exists():
        print("Add your anonymized CSV to data/ and rerun.")
        return

    stats = pd.read_csv(DATA)
    goals_map = dict(zip(stats["Player"], stats["Metric1"]))  # adjust cols

    df = pd.read_csv(OUT / "responses_sample.csv")

    mismatches = []

    for idx, row in df.iterrows():
        text = str(row["response_text"])
        for match in GOALS_RE.finditer(text):
            player, num = match.group(1), int(match.group(2))
            true_goals = goals_map.get(player)
            if true_goals is not None and num != true_goals:
                mismatches.append(
                    dict(
                        row_index=idx,
                        player=player,
                        mentioned_goals=num,
                        true_goals=true_goals,
                        condition=row["condition"],
                        model=row["model"],
                    )
                )

    if mismatches:
        out_df = pd.DataFrame(mismatches)
        out_df.to_csv(OUT / "claim_mismatches.csv", index=False)
        print("Found", len(out_df), "potential factual mismatches.")
    else:
        print("No obvious numeric mismatches found.")

if __name__ == "__main__":
    main()