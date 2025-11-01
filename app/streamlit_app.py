import json, os
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Can AI Predict Itself?", layout="wide")
st.title("🤖 Can AI Predict Itself?")
st.write("""This demo aggregates forecasts *given by AI models* about AI's own future.
Load your responses JSON to explore timelines, uncertainty, and narratives.
""")

default_path = "data/responses.json"
path = st.text_input("Path to responses JSON", value=default_path)

if os.path.exists(path):
    with open(path, "r", encoding="utf-8") as f:
        bundle = json.load(f)
    df = pd.json_normalize(bundle["responses"])
    st.subheader("Forecasts by Model")
    st.dataframe(df[["model", "core_forecast.most_likely_year", "core_forecast.ci_90"]])

    st.subheader("Most Likely Year (Bar Chart)")
    fig, ax = plt.subplots()
    ax.bar(df["model"], df["core_forecast.most_likely_year"])
    ax.set_ylabel("Year")
    ax.set_title("Model Self-Forecasts")
    st.pyplot(fig)

    st.subheader("Narratives")
    for _, row in df.iterrows():
        st.markdown(f"### {row['model']}")
        st.write(row["core_forecast.narrative"])
else:
    st.warning("File not found. Generate with scripts/collect_responses.py or use data/sample_responses.json.")
