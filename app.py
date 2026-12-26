import streamlit as st

st.set_page_config(page_title="MedPrime", layout="wide")
page = st.navigation([
    st.Page("catalogue.py", title="Medicine catalogue", default=True),
    st.Page("pages/1_Review_language.py", title="Review sentiment", url_path="Review_language"),
])
page.run()
