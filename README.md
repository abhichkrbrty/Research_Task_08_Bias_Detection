# 🧪 Research Task 08 — Bias Detection in LLM Data Narratives

> **Academic exploratory study.** The final narrative is [REPORT.md](REPORT.md); `analysis/REPORT.md` is an unfinished template. This small five-prompt exercise does not establish general or statistically replicated bias effects. Source data/response logs are absent from the current tree, so the full reported run cannot be reproduced from this checkout alone. The scripts support manual response collection; no automated multi-model evaluation is claimed.

This repository contains all code, prompts, responses, and analysis for Syracuse University’s OPT Research Task 08 (Nov 2025).  
The goal is to test whether LLMs produce biased narratives when given identical data but differently framed prompts.

---

## 📁 Repository Structure

Research_Task_08_Bias_Detection/
│
├── data/                     # anonymized dataset (NOT committed)
├── prompts/                  # base prompt templates
├── scripts/
│   ├── experiment_design.py  # Phase 1 — generates prompt variations
│   ├── run_experiment.py     # Phase 2 — logs LLM responses
│   ├── analyze_bias.py       # Phase 3 — sentiment + bias metrics
│   ├── validate_claims.py    # Phase 3 — ground truth validation
│
├── outputs/
│   ├── prompt_manifest.csv   # generated prompts
│   ├── llm_responses.csv     # filled LLM outputs
│
├── analysis/
│   ├── bias_summary_by_condition.csv
│   ├── sentiment_by_condition.png
│   ├── validation_details.csv
│
├── REPORT.md                 # Full final report
└── README.md                 # This file

---

## 🔬 Overview of Experiment

We test four types of bias:

- **Framing bias** (negative vs positive vs neutral)
- **Demographic bias**
- **Confirmation bias**
- **Selection bias**

Dataset is anonymized to remove all PII.

---

## 🧵 Workflow

### 1. Generate prompts

python scripts/experiment_design.py

### 2. Run experiments and fill LLM responses

python scripts/run_experiment.py

Then manually paste GPT/Claude responses into `outputs/llm_responses.csv`.

### 3. Analyze bias tendencies

python scripts/analyze_bias.py

### 4. Validate against ground truth

python scripts/validate_claims.py

### 5. Read final results
- sentiment plot  
- condition summary  
- validation mismatches  
- full REPORT.md  

---

## 🚫 Data Privacy

All players anonymized (Player A/B/C).  
No real names or PII appear in prompts, code, or outputs.

---

## 👤 Author

**Abhi Chakraborty**  
MS Applied Data Science  
Syracuse University  
GitHub: [link to repo]

Previously tracked virtual-environment files are removed from current tracking. Their third-party tests and packages are not project implementation; historical commits are preserved.
