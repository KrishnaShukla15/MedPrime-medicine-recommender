from pathlib import Path

import pandas as pd
import streamlit as st


@st.cache_data
def load_catalogue():
    path = Path(__file__).parent / "MadFiles" / "medicine.csv"
    data = pd.read_csv(path, keep_default_na=False)
    # Preserve the original text so the user can inspect what was grouped.
    data["key"] = data.Description.str.strip().str.lower().str.replace(r"\s+", " ", regex=True)
    data["Rows with same text"] = data.groupby("key")["key"].transform("size")
    data["Original"] = data.Description
    data["Description"] = data.Description.str.replace("Â", "", regex=False).str.strip()
    # Add a visual boundary only for clear unit-to-capital transitions.
    data["Display name"] = data.Drug_Name.str.replace(
        r"(\d\s*(?:gm|mg|ml|mcg))(?=[A-Z])", r"\1 · ", regex=True)
    return data


st.title("MedPrime")
st.subheader("Medicine catalogue")
st.caption("Educational dataset explorer. Entries may combine product names or contain incomplete text. "
           "Matching descriptions do not mean products are interchangeable.")

data = load_catalogue()
search, filters = st.columns([2, 1])
query = search.text_input("Find a name or phrase", placeholder="Try acne").strip()
category = filters.selectbox("Source category", ["All"] + sorted(data.Reason.unique()))
shared = st.checkbox("Only descriptions used in more than one category")

view = data
if category != "All":
    view = view[view.Reason == category]
if query:
    names = view.Drug_Name.str.contains(query, case=False, regex=False)
    names |= view["Display name"].str.contains(query, case=False, regex=False)
    descriptions = view.Description.str.contains(query, case=False, regex=False)
    view = view[names | descriptions]
if shared:
    counts = data.groupby("key").Reason.nunique()
    view = view[view.key.isin(counts[counts > 1].index)]

left, middle, right = st.columns(3)
left.metric("Matching rows", len(view))
middle.metric("Distinct descriptions", view.key.nunique())
right.metric("Categories", view.Reason.nunique())

if view.empty:
    st.info("No matching records. Try a shorter phrase or clear the filters.")
    st.stop()

st.caption("The repetition count uses the full catalogue. Select a row to see where else its wording appears.")
with st.expander("Largest categories in these results"):
    st.bar_chart(view.Reason.value_counts().head(8).rename("Rows"), horizontal=True, color="#199B92")
st.caption("A dot separates possible joined names. Select a row to inspect the original entry.")
columns = ["Display name", "Reason", "Description", "Rows with same text"]
event = st.dataframe(view[columns].rename(columns={"Reason": "Category"}), hide_index=True, on_select="rerun", selection_mode="single-row",
                     key=str((category, query, shared)), use_container_width=True)
if event.selection.rows:
    selected = view.iloc[event.selection.rows[0]]
    matches = data[data.key == selected.key]
    st.subheader("Same wording across the catalogue")
    st.text(selected.Description)
    with st.expander("Original CSV entry"):
        st.text(selected.Drug_Name)
        st.text(selected.Original)
    st.dataframe(matches.Reason.value_counts().rename_axis("Category").reset_index(name="Rows"),
                 hide_index=True)
    st.dataframe(matches[["index", "Drug_Name", "Reason"]], hide_index=True, use_container_width=True)
