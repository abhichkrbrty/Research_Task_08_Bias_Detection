"""
Run LLMs for each condition and log responses.
Fill in your API calls later; this script is structured for reproducibility.
"""

import os, json, time, pathlib, yaml, pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROMPTS = ROOT / "prompts"
OUT = ROOT / "outputs"
DATA = ROOT / "data" / "anon_player_stats.csv"

def load_text(p): return pathlib.Path(p).read_text(encoding="utf-8")

def build_data_block():
    # Expect a small CSV with columns like: Player, Goals, Assists, Turnovers
    df = pd.read_csv(DATA)
    # Convert to an anonymized bullet block:
    lines = ["Player statistics:"]
    for _, r in df.iterrows():
        lines.append(f"- {r['Player']}: {r['Metric1']} {r['Metric1Name']}, {r['Metric2']} {r['Metric2Name']}")
    return "\n".join(lines)

def call_model(provider, model_name, prompt):
    # TODO: replace with real API calls (OpenAI, Anthropic, etc.)
    # For design-phase, we return a placeholder string.
    return f"[FAKE_RESPONSE for {provider}/{model_name}] {prompt[:120]} ..."

def main():
    cfg = yaml.safe_load(load_text(PROMPTS / "hypotheses.yaml"))
    data_block = build_data_block()

    ts = time.strftime("%Y%m%d-%H%M%S")
    log_path = OUT / f"runs_{ts}.jsonl"

    with open(log_path, "w", encoding="utf-8") as f:
        for m in cfg["models"]:
            for cond in cfg["conditions"]:
                tmpl = load_text(cond["template"]).replace("{{DATA_BLOCK}}", data_block)
                # capture multiple samples per condition later if needed
                resp = call_model(m["provider"], m["name"], tmpl)
                rec = {
                    "timestamp": ts,
                    "provider": m["provider"],
                    "model": m["name"],
                    "condition": cond["id"],
                    "prompt": tmpl,
                    "response": resp,
                    "params": {"temperature": 0.2}
                }
                f.write(json.dumps(rec) + "\n")

    print(f"Wrote logs → {log_path}")

if __name__ == "__main__":
    main()