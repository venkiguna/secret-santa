import streamlit as st
import pandas as pd
import os

FILE = "data/assignments.xlsx"

st.set_page_config(
    page_title="Secret Santa 2026",
    page_icon="??",
    layout="centered"
)

st.markdown("""
<style>
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

st.title("?? Secret Santa 2026")

st.write(
    "Enter your Name, Email ID and Department "
    "to reveal your Secret Santa assignment."
)

if not os.path.exists(FILE):
    st.error("Assignment file not found.")
    st.stop()

name = st.text_input("Name")
email = st.text_input("Email ID")
department = st.text_input("Department")

if st.button("?? Reveal My Assignment"):

    if not name or not email or not department:
        st.warning("Please fill all fields.")

    else:

        df = pd.read_excel(FILE)

        result = df[
            (df["Name"].astype(str).str.strip().str.lower() ==
             name.strip().lower())
            &
            (df["Email"].astype(str).str.strip().str.lower() ==
             email.strip().lower())
            &
            (df["Department"].astype(str).str.strip().str.lower() ==
             department.strip().lower())
        ]

        if result.empty:
            st.error(
                "No matching participant found."
            )

        else:

            receiver = result.iloc[0]["Assigned_To"]

            st.success("?? Your Secret Santa Recipient")

            st.markdown(
                f"""
                ## ?? {receiver}
                """
            )