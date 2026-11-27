import streamlit as st
import pandas as pd

FILE = "data/assignments.xlsx"

st.set_page_config(
    page_title="Secret Santa",
    page_icon="??"
)

st.title("?? Secret Santa")

name = st.text_input(
    "Enter Name"
)

ntbi = st.text_input(
    "Enter NTBI"
)

if st.button(
    "Reveal My Assignment"
):

    df = pd.read_excel(FILE)

    row = df[
        (
            df["Name"]
            .astype(str)
            .str.lower()
            ==
            name.lower()
        )
        &
        (
            df["NTBI"]
            .astype(str)
            ==
            ntbi
        )
    ]

    if row.empty:

        st.error(
            "Invalid Name or NTBI"
        )

    else:

        idx = row.index[0]

        viewed = str(
            row.iloc[0]["Viewed"]
        )

        if viewed == "Yes":

            st.warning(
                """
                Assignment already viewed.

                Please contact organizer.
                """
            )

        else:

            assigned = (
                row.iloc[0]
                ["AssignedPerson"]
            )

            st.success(
                f"""
                ?? Your Secret Santa is:

                {assigned}
                """
            )

            df.loc[
                idx,
                "Viewed"
            ] = "Yes"

            df.to_excel(
                FILE,
                index=False
            )

            st.balloons()
st.set_page_config(
    page_title="Secret Santa 2026",
    page_icon="??",
    initial_sidebar_state="collapsed"
)

hide = """
<style>
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}
</style>
"""

st.markdown(hide, unsafe_allow_html=True)            