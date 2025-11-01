"""
Very basic claim checker stub.
Later: parse bullet claims from responses and verify against ground truth CSV.
"""
import pathlib, pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "anon_player_stats.csv"

def main():
    if not DATA.exists():
        print("Add your anonymized CSV to data/ and rerun.")
        return
    df = pd.read_csv(DATA)
    print("Ground truth loaded with columns:", list(df.columns))
    print("TODO: implement claim extraction + numeric checks.")

if __name__ == "__main__":
    main()