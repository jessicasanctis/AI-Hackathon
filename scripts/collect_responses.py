"""Collect responses from multiple models.
Edit the `MODELS` list and provider-specific calls. This script shows the schema and
mock collection so you can run end-to-end without keys.
"""
import os, argparse, json, random
from utils import save_json, new_run_id

MODELS = [
    {"name": "Example-Model-A", "provider": "mock"},
    {"name": "Example-Model-B", "provider": "mock"},
    # Add: {"name": "gpt-4o", "provider": "openai"}, etc.
]

def ask_core_forecast(model_name):
    # Replace with real API calls. Here we return mock data.
    base_year = random.choice([2030, 2032, 2035, 2036])
    return {
        "most_likely_year": base_year,
        "ci_90": [base_year-3, base_year+10],
        "earlier_signals": ["Cheaper compute", "Better reasoning", "Multi-agent research"],
        "later_signals": ["Regulation", "Data limits", "Plateau"],
        "narrative": "Narrative stub for " + model_name,
        "assumptions": ["Scaling trends continue"]
    }

def ask_calibration():
    return {
        "p_by_year": {"2027": round(random.random()*0.3,2),
                      "2030": round(0.2+random.random()*0.4,2),
                      "2035": round(0.4+random.random()*0.4,2),
                      "2040": round(0.6+random.random()*0.35,2)},
        "justification": "Mock probabilities"
    }

def ask_governance():
    return {
        "risks": ["Misuse", "Speculative deployment"],
        "governance": ["Eval requirements", "Incident reporting"]
    }

def main(out_path):
    bundle = {"metadata": {"protocol_version":"v1"}, "responses": []}
    for m in MODELS:
        entry = {
            "model": m["name"],
            "run_id": new_run_id(),
            "core_forecast": ask_core_forecast(m["name"]),
            "calibration": ask_calibration(),
            "governance": ask_governance(),
        }
        bundle["responses"].append(entry)
    save_json(bundle, out_path)
    print(f"Saved mock responses -> {out_path}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/responses.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    main(args.out)
