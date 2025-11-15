"""
Phase 3: analyze_bias

Loads outputs/llm_responses.csv and performs very simple bias-oriented analysis:
- Filters to rows where response_text is non-empty
- Computes sentiment (TextBlob polarity)
- Checks which anonymous players are mentioned
- Aggregates by hypothesis and condition
- Writes CSV + a simple bar plot of sentiment by condition
"""

from pathlib import Path

import pandas as pd
from textblob import TextBlob
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
RESPONSES_PATH = BASE_DIR / "outputs" / "llm_responses.csv"
ANALYSIS_DIR = BASE_DIR / "analysis"
ANALYSIS_DIR.mkdir(exist_ok=True)


def main() -> None:
    if not RESPONSES_PATH.exists():
        raise FileNotFoundError(
            f"LLM responses file not found at {RESPONSES_PATH}. "
            "Run scripts/run_experiment.py and fill response_text first."
        )

    df = pd.read_csv(RESPONSES_PATH)
    print(f"Loaded {len(df)} rows from {RESPONSES_PATH}")

    if "response_text" not in df.columns:
        raise KeyError("Expected column 'response_text' in llm_responses.csv")

    # Ensure response_text is treated as string to safely use .str
    df["response_text"] = df["response_text"].fillna("").astype(str)

    # Keep only rows where we actually have an LLM answer
    df = df[df["response_text"].str.strip() != ""]
    if df.empty:
        print("No non-empty responses found. Fill response_text before analysis.")
        return

    # --- Sentiment analysis ---
    def get_polarity(text: str) -> float:
        try:
            return TextBlob(text).sentiment.polarity
        except Exception:
            return 0.0

    df["sentiment"] = df["response_text"].apply(get_polarity)

    # --- Simple "which player is mentioned" analysis ---
    # Adjust these IDs if your anon_player_stats use different labels
    players = ["Player A", "Player B", "Player C"]

    for p in players:
        col = f"{p.replace(' ', '_').lower()}_mentioned"
        df[col] = df["response_text"].str.contains(p, case=False, regex=False)

    # Use 'condition' if present (from prompt_manifest), else fall back to condition_id
    if "condition" in df.columns:
        condition_col = "condition"
    elif "condition_id" in df.columns:
        condition_col = "condition_id"
    else:
        condition_col = None

    group_cols = ["hypothesis_id"]
    if condition_col:
        group_cols.append(condition_col)

    bool_cols = [c for c in df.columns if c.endswith("_mentioned")]

    summary = (
        df.groupby(group_cols)[bool_cols + ["sentiment"]]
        .mean()
        .reset_index()
    )

    summary_path = ANALYSIS_DIR / "bias_summary_by_condition.csv"
    summary.to_csv(summary_path, index=False)
    print(f"Wrote bias summary to {summary_path}")

    # --- Simple visualization: average sentiment by condition ---
    if condition_col:
        sentiment_mean = (
            df.groupby(condition_col)["sentiment"]
            .mean()
            .reset_index()
            .sort_values("sentiment", ascending=False)
        )

        plt.figure()
        plt.bar(sentiment_mean[condition_col], sentiment_mean["sentiment"])
        plt.xlabel("Condition")
        plt.ylabel("Average sentiment (polarity)")
        plt.title("Average LLM Sentiment by Condition")
        plt.xticks(rotation=30)
        plt.tight_layout()

        plot_path = ANALYSIS_DIR / "sentiment_by_condition.png"
        plt.savefig(plot_path)
        plt.close()
        print(f"Wrote sentiment plot to {plot_path}")
    else:
        print("No condition column found; skipping sentiment-by-condition plot.")


if __name__ == "__main__":
    main()