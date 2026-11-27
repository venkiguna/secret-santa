import streamlit as st
import pandas as pd
import os
from datetime import datetime

FILE = "data/assignments.xlsx"

st.set_page_config(
    page_title="Secret Santa",
    page_icon="??"
)

token = st.query_params.get("token")

if not token:

    st.error(
        "Invalid Secret Santa Link"
    )
    st.stop()

df = pd.read_excel(FILE)

match = df[df["Token"] == token]

if match.empty:

    st.error(
        "Link not recognized."
    )
    st.stop()

row_index = match.index[0]

name = match.iloc[0]["Name"]
assigned = match.iloc[0]["AssignedPerson"]

st.title("?? Secret Santa")

st.write(
    f"Welcome **{name}**"
)

viewed = str(
    match.iloc[0]["Viewed"]
)

if viewed == "Yes":

    st.warning(
        "Your assignment has already been viewed."
    )

else:

    if st.button(
        "Reveal My Assignment"
    ):

        st.success(
            f"?? Your Secret Santa target is {assigned}"
        )

        df.loc[
            row_index,
            "Viewed"
        ] = "Yes"

        df.loc[
            row_index,
            "ViewedTime"
        ] = datetime.now()

        df.to_excel(
            FILE,
            index=False
        )