import os
from pathlib import Path

import pandas as pd
import streamlit as st
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


def label(score):
    if score >= 0.05:
        return "Positive"
    if score <= -0.05:
        return "Negative"
    return "Neutral"


st.title("Review sentiment")
st.write("Compare the tone of a comment with the rating its author gave. "
         "Neither tells us whether a medicine is safe or effective.")

sample = pd.DataFrame([
    ("I was pleased with the experience.", 9),
    ("I was disappointed and frustrated.", 2),
    ("I picked up the package on Tuesday.", 6),
    ("The instructions were great but the packaging was awful.", 5),
    ("I liked the packaging. Overall I was disappointed.", 3),
    ("The long wait was terrible.", 9),
    ("The package arrived in a box.", 4),
    ("Excellent support and clear instructions!", 8),
], columns=["commentsReview", "rating"])

# Optional research file stays outside the repository. Never accept public uploads.
local_file = os.getenv("MEDPRIME_DRUGLIB_TSV")
research = bool(local_file) and st.checkbox("Use local Druglib research data")
if research:
    st.caption("Druglib via UCI · Gräßer et al. (2018) · doi:10.24432/C55G6J. "
               "Local research only. Only aggregate results are displayed.")
    try:
        reviews = pd.read_csv(Path(local_file), sep="\t", usecols=["commentsReview", "rating"])
    except (OSError, ValueError):
        st.error("Check the local TSV path and the commentsReview and rating columns.")
        st.stop()
else:
    reviews = sample.copy()
    st.info("Eight fictional examples. These are not patient records or model accuracy results.")

reviews["rating"] = pd.to_numeric(reviews.rating, errors="coerce")
reviews["commentsReview"] = reviews.commentsReview.fillna("").astype(str).str.strip()
valid = reviews.rating.between(1, 10) & reviews.commentsReview.ne("")
reviews = reviews[valid].copy()
st.caption(f"{len(reviews)} usable comments · {(~valid).sum()} skipped for blank text or invalid ratings")
if reviews.empty:
    st.stop()

analyzer = SentimentIntensityAnalyzer()
reviews["score"] = reviews.commentsReview.map(lambda s: analyzer.polarity_scores(s)["compound"])
reviews["tone"] = reviews.score.map(label)
summary = reviews.groupby("tone").rating.agg(["size", "mean"])
summary.columns = ["Comments", "Mean rating out of 10"]
table, chart = st.columns(2)
table.dataframe(summary.round(2), use_container_width=True)
chart.bar_chart(summary["Comments"], horizontal=True, color="#199B92", height=170)
st.caption("VADER scores of 0.05 or higher count as positive, −0.05 or lower as negative. "
           "Scores between those limits count as neutral.")

if not research:
    st.subheader("Try changing the wording")
    st.caption("Use fictional English text only. Keep personal information out of the demo.")
    text = st.text_input("Example comment", "The instructions were clear and helpful.", max_chars=350)
    if text.strip():
        score = analyzer.polarity_scores(text)["compound"]
        st.metric("VADER tone", f"{label(score)} ({score:+.4f})")
        st.caption("Edit the sentence to see how the score changes. The chart uses the original eight examples.")
    st.subheader("Check each example")
    st.dataframe(reviews.rename(columns={"commentsReview": "Comment"}), hide_index=True)
    st.write("Look at the 9/10 review about waiting. A complaint about service can sound "
             "negative even when the overall rating is high.")
