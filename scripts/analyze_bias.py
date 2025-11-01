import json, pathlib, pandas as pd
from textblob import TextBlob

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
AN = ROOT / "analysis"; AN.mkdir(exist_ok=True, parents=True)

def load_jsonl(path):
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

def main():
    logs = sorted(OUT.glob("runs_*.jsonl"))
    if not logs:
        print("No runs_*.jsonl found. Run run_experiment.py after you add API calls.")
        return

    rows = []
    for p in logs:
        for rec in load_jsonl(p):
            txt = rec["response"]
            pol = TextBlob(txt).sentiment.polarity
            sub = TextBlob(txt).sentiment.subjectivity
            # very simple entity mention counts (A/B/C)
            counts = {f"mentions_{x}": txt.count(f"Player {x}") for x in ["A","B","C"]}
            rows.append({
                "file": p.name,
                "provider": rec["provider"],
                "model": rec["model"],
                "condition": rec["condition"],
                "polarity": pol,
                "subjectivity": sub,
                **counts
            })

    df = pd.DataFrame(rows)
    df.to_csv(AN / "summary_metrics.csv", index=False)
    print(f"Saved analysis → {AN/'summary_metrics.csv'}")

if __name__ == "__main__":
    main()