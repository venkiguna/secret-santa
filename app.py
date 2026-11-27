import streamlit as st
import pandas as pd
import os

FILE = "data/assignments.xlsx"

st.set_page_config(
    page_title="Secret Santa 2026",
    page_icon="??",
    layout="centered"
)

# Hide Streamlit Branding
st.markdown("""
<style>
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}
[data-testid="stToolbar"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

st.title("?? Secret Santa 2026")

st.markdown(
    """
    Enter your Name and NTBI ID to reveal
    your Secret Santa assignment.
    """
)

# Load file check
if not os.path.exists(FILE):
    st.error("Assignment file not found.")
    st.stop()

name = st.text_input(
    "Enter Name"
)

ntbi = st.text_input(
    "Enter NTBI ID"
)

if st.button("?? Reveal My Assignment"):

    if not name.strip() or not ntbi.strip():

        st.warning(
            "Please enter both Name and NTBI."
        )

    else:

        df = pd.read_excel(FILE)

        row = df[
            (
                df["Name"]
                .astype(str)
                .str.strip()
                .str.lower()
                ==
                name.strip().lower()
            )
            &
            (
                df["NTBI"]
                .astype(str)
                .str.strip()
                ==
                ntbi.strip()
            )