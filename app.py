import streamlit as st
import pandas as pd
import os

FILE = "data/assignments.xlsx"

st.set_page_config(
    page_title="Secret Santa 2026",
    page_icon="??",
    layout="centered"
)

# Hide Streamlit branding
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

st.markdown("""
Enter your **Name** and **NTBI ID** to reveal your Secret Santa assignment.
""")

# Check if assignment file exists
if not os.path.exists(FILE):
    st.error("Assignment file not found.")
    st.stop()

name = st.text_input("Enter Name")
ntbi = st.text_input("Enter NTBI ID")

if st.button("?? Reveal My Assignment"):

    if not name.strip() or not ntbi.strip():
        st.warning("Please enter both Name and NTBI ID.")

    else:
        try:
            df = pd.read_excel(FILE)

            # Validate required columns
            required_columns = ["Name", "NTBI"]
            missing_columns = [
                col for col in required_columns if col not in df.columns
            ]

            if missing_columns:
                st.error(
                    f"Missing columns in Excel file: {', '.join(missing_columns)}"
                )
                st.stop()

            # Filter matching record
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
            ]

            if row.empty:
                st.error("No matching record found. Please check your Name and NTBI ID.")

            else:
                # Change column name below if your recipient column is named differently
                recipient_column = "Assigned_To"

                if recipient_column not in df.columns:
                    st.error(
                        f"Column '{recipient_column}' not found in assignments.xlsx"
                    )
                    st.stop()

                recipient = row.iloc[0][recipient_column]

                st.success("Your Secret Santa assignment is:")
                st.markdown(f"## ?? {recipient}")

        except Exception as e:
            st.error(f"Error reading assignment file: {e}")