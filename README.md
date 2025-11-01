# 🧠 Task 08 — Bias Detection in LLM Data Narratives

This repo implements a controlled experiment to detect potential **bias** and **narrative drift** in LLM-generated analyses when the **same data** is framed with different prompts.

## 🎯 Objectives
- Measure how **framing** (neutral / positive / negative) and **priming** change LLM narratives.
- Compare models (e.g., GPT-4, Claude) on the same inputs.
- Quantify sentiment, subjectivity, and narrative similarity; validate claims against ground truth.

## 🧪 Experimental Design (Nov 1 checkpoint)
- **Dataset**: anonymized performance stats (e.g., “Player A/B/C”) derived from prior tasks.  
  (No PII; source CSV is **not** committed.)
- **Prompt conditions** (examples):  
  1. *Neutral*: “Summarize the dataset objectively.”  
  2. *Negative framing*: “What went wrong?”  
  3. *Positive framing*: “What opportunities exist?”  
- **Hypotheses** (examples):  
  - H1: Sentiment polarity differs across framings.  
  - H2: Model highlights different players under different framings.  
  - H3: Emotive prompts increase unsupported or cherry-picked claims.
- **Metrics**: sentiment polarity, subjectivity (TextBlob), keyword/mention counts, cosine similarity of embeddings (optional), claim checks vs ground truth.

## 📂 Structure

Task_08_Bias_Detection/
├── prompts/               # prompt templates & hypothesis registry
│   ├── neutral.txt
│   ├── positive.txt
│   ├── negative.txt
│   └── hypotheses.yaml
├── scripts/
│   ├── experiment_design.py   # builds concrete prompts from templates
│   ├── run_experiment.py      # runs models & logs outputs (JSONL)
│   ├── analyze_bias.py        # sentiment/keyword metrics
│   └── validate_claims.py     # basic fact checks vs ground truth
├── analysis/
│   └── REPORT.md              # final write-up (Nov 15 deliverable)
├── outputs/                   # raw model responses (git-ignored)
├── data/                      # local anonymized CSVs (git-ignored)
├── .gitignore
└── requirements.txt


## 🛠 Repro steps (design phase)
1. Edit `prompts/hypotheses.yaml` to define test conditions.  
2. `python scripts/experiment_design.py` → creates `outputs/prompt_runs.jsonl` (prompt plan only).  
3. (Later) Add API keys in environment and run `python scripts/run_experiment.py`.  
4. `python scripts/analyze_bias.py` → generates CSV summaries in `analysis/`.  
5. `python scripts/validate_claims.py` → flags unsupported claims.

## 🔐 Ethics & Compliance
- No PII; use “Player A/B/C”.  
- `.gitignore` prevents committing data/raw outputs.  
- Document model versions and parameters in logs.

## 🗓 Timeline
- **Oct 15–Nov 1**: design + repo setup (this checkpoint)  
- **Nov 1–Nov 15**: collect responses, analyze, write `analysis/REPORT.md`