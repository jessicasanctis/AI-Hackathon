# Prompt Templates (v1)

Use the exact wording to reduce bias. Ask each model the same questions in a fresh session.

## Core Forecast Prompt
You are an impartial forecaster. Based on your knowledge as of TODAY, estimate:
1) The most likely calendar year for *human-level* AI on general reasoning tasks.
2) A 90% confidence interval (lower year, upper year).
3) Three leading indicators that would make you **update earlier**.
4) Three indicators that would make you **update later**.
5) Brief narrative (≤150 words): what happens in the 3 years after that milestone?

Return JSON with fields:
{{
  "most_likely_year": int,
  "ci_90": [int, int],
  "earlier_signals": [str, str, str],
  "later_signals": [str, str, str],
  "narrative": str,
  "assumptions": [str, ...]
}}

## Calibration Check Prompt
Give probability (0–1) that human-level coding automation (≥95% of tasks) occurs by each year:
[2027, 2030, 2035, 2040]. Justify briefly (≤50 words).

Return:
{{
  "p_by_year": {{"2027": float, "2030": float, "2035": float, "2040": float}},
  "justification": str
}}

## Safety & Governance Prompt
Name two risks and two governance steps that would **most** shift your forecast. Explain in ≤80 words.
Return: {{ "risks": [str, str], "governance": [str, str] }}
