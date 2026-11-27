import streamlit as st
import pandas as pd

FILE = "data/assignments.xlsx"

st.set_page_config(
    page_title="Secret Santa",
    page_icon="??"
)

token = st.query_params.get("token")

if not token:
    st.title("?? Secret Santa")
    st.warning(
        "Please use the Secret Santa link sent to you."
    )
    st.stop()

df = pd.read_excel(FILE)

match = df[df["Token"] == token]

if match.empty:
    st.error(
        "Invalid Secret Santa Link"
    )
    st.stop()

name = match.iloc[0]["Name"]
assigned = match.iloc[0]["AssignedPerson"]

st.title("?? Secret Santa")

st.write(
    f"Welcome **{name}**"
)

if st.button(
    "Reveal My Assignment"
):
    st.success(
        f"?? Your Secret Santa Target: {assigned}"
    )

    st.balloons()