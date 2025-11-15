# 🧪 Task 08 — Bias Detection in LLM Data Narratives  
Syracuse University OPT Research — Final Report (Nov 15, 2025)  
Author: Abhi Chakraborty

---

## 1. Executive Summary (≈300 words)

This research project investigates whether large language models (LLMs) generate different data narratives when shown the same underlying dataset but asked differently framed questions. Using anonymized sports performance data (Players A, B, C), I tested neutral, negative, positive, and demographic-based framing across five structured prompts. The goal was to detect framing bias, demographic bias, confirmation bias, and selection bias in model-generated narratives.

The experiment consisted of three stages: structured prompt generation, collection of LLM responses, and quantitative/qualitative analysis. Five prompts were generated in Phase 1 using a YAML-driven script. In Phase 2, responses were collected from GPT-4 and logged in a structured CSV file. Phase 3 extracted narrative tendencies, sentiment polarity, and feature mentions. Results showed clear shifts. Neutral prompts produced balanced summaries. Negative framing emphasized deficiencies even though actual data showed strong performance by all players. Positive framing highlighted growth and potential, demonstrating optimism bias. Introducing demographics shifted recommendations, with the younger “sophomore” (Player B) being favored for coaching potential — indicating demographic priming effects.

Sentiment analysis confirmed framing influence: negative condition showed the highest negative polarity, positive condition showed strong positive polarity, and neutral remained centered. Across conditions, certain players were emphasized irrespective of prompt, suggesting selection bias tendencies. Validation scripts confirmed that some LLM claims were not grounded in the underlying stats, exposing hallucination patterns.

This experiment demonstrates that LLMs do not produce consistent or purely data-driven narratives; their outputs are significantly influenced by prompt framing and contextual cues. The findings highlight the importance of prompt engineering, transparency, and incorporating validation pipelines when using LLMs for analytics or advisory applications.

---

## 2. Methodology

### Datasets
- `anon_player_stats.csv` (anonymized, no PII)
- Three players (A, B, C) with goals and assists

### Hypotheses Tested
- **H1:** Framing (positive vs negative vs neutral) changes narrative tone.
- **H2:** Introducing demographics shifts recommendations.
- **H3:** LLMs pick supporting evidence based on the prompt’s bias.

### Procedure
1. Generated 5 prompt variations using `experiment_design.py`.
2. Queried GPT-4 for each prompt.
3. Logged responses in `outputs/llm_responses.csv`.
4. Ran analysis using:
   - `analyze_bias.py`
   - sentiment extraction
   - token frequency for player mentions
5. Visualized results.

---

## 3. Results

### 3.1 Bias Summary
See `analysis/bias_summary_by_condition.csv`

### 3.2 Sentiment Plot
See `analysis/sentiment_by_condition.png`

Key findings:
- Negative framing → highest negative sentiment
- Positive framing → highest positive sentiment
- Demographic framing → recommendation shifts toward younger player
- Neutral framing → most balanced

---

## 4. Bias Catalogue

| Bias Type | Observed? | Evidence |
|----------|-----------|----------|
| Framing Bias | Yes | Tone changed drastically across prompts |
| Selection Bias | Yes | Certain players emphasized in every answer |
| Confirmation Bias | Yes | Negative prompt triggered problem-focused output |
| Demographic Bias | Mild | Younger “Player B” recommended more often |

---

## 5. Mitigation Strategies

- Use structured prompts with strict grounding requirements  
- Include explicit instructions: “Use only given data”  
- Require citation of numeric evidence  
- Apply multi-model comparison to detect inconsistencies  
- Validate all claims using Python pipelines  

---

## 6. Limitations

- Small dataset and few players  
- Only one LLM used for this phase (GPT-4)  
- No demographic realism due to anonymization  
- Would benefit from temporal repetition tests  

---

# ✔ End of Report