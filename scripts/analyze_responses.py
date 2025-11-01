"""Analyze collected responses and produce summary stats + simple plots."""
import argparse, os, json, statistics as stats
from utils import load_json, save_json
import matplotlib.pyplot as plt

def summarize(bundle):
    years = []
    for r in bundle["responses"]:
        years.append(r["core_forecast"]["most_likely_year"])
    summary = {
        "n_models": len(bundle["responses"]),
        "mean_year": sum(years)/len(years) if years else None,
        "median_year": stats.median(years) if years else None,
        "years": years
    }
    return summary

def make_plots(bundle, out_dir):
    years = [r["core_forecast"]["most_likely_year"] for r in bundle["responses"]]
    models = [r["model"] for r in bundle["responses"]]
    # Bar chart
    plt.figure()
    plt.bar(models, years)
    plt.xticks(rotation=20, ha="right")
    plt.ylabel("Most likely year")
    plt.title("Model self-forecast: most likely year")
    os.makedirs(out_dir, exist_ok=True)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "most_likely_years.png"))
    plt.close()

def main(in_path, out_path):
    bundle = load_json(in_path)
    summary = summarize(bundle)
    save_json(summary, out_path)
    make_plots(bundle, os.path.dirname(out_path))
    print(f"Saved analysis -> {out_path}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_path", default="data/sample_responses.json")
    ap.add_argument("--out", dest="out_path", default="data/analysis.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out_path), exist_ok=True)
    main(args.in_path, args.out_path)
