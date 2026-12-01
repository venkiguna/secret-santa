import streamlit as st
import pandas as pd
import os
import base64

ASSIGNMENT_FILE = "data/assignments.xlsx"
GIF_FILE = "assets/christmas.gif"

st.set_page_config(
    page_title="Let the Magic Begin: Secret Santa Lucky Draw",
    layout="centered"
)

# --------------------------------------------------
# BACKGROUND GIF
# --------------------------------------------------

if os.path.exists(GIF_FILE):

    with open(GIF_FILE, "rb") as f:
        data = f.read()

    encoded = base64.b64encode(data).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image: url("data:image/gif;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        #MainMenu {{
            visibility:hidden;
        }}

        footer {{
            visibility:hidden;
        }}

        header {{
            visibility:hidden;
        }}

        [data-testid="stToolbar"] {{
            display:none;
        }}

        .main-title {{
            color:white;
            text-align:center;
            font-size:60px;
            font-weight:900;
            text-shadow: 3px 3px 8px black;
            margin-bottom:30px;
        }}

        .stTextInput label {{
            color:white !important;
            font-size:26px !important;
            font-weight:bold !important;
            text-shadow: 2px 2px 4px black !important;
        }}

        .stTextInput input {{
            background: rgba(0,0,0,0.75) !important;
            color:white !important;
            border: 2px solid white !important;
            border-radius:10px !important;
            font-size:18px !important;
        }}

        .stButton button {{
            background:#c1121f !important;
            color:white !important;
            font-size:20px !important;
            font-weight:bold !important;
            border-radius:10px !important;
            border:2px solid white !important;
            padding:10px 25px !important;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.markdown(
    """
    <div class="main-title">
        Secret Santa 2026
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# INPUTS
# --------------------------------------------------

name = st.text_input(
    "NAME",
    key="name"
)

email = st.text_input(
    "EMAIL ID",
    key="email"
)

department = st.text_input(
    "DEPARTMENT",
    key="department"
)

# --------------------------------------------------
# BUTTON
# --------------------------------------------------

if st.button("Reveal My Assignment"):

    if not name.strip():
        st.warning("Please enter Name")

    elif not email.strip():
        st.warning("Please enter Email ID")

    elif not department.strip():
        st.warning("Please enter Department")

    elif not os.path.exists(ASSIGNMENT_FILE):
        st.error("assignments.xlsx not found")

    else:

        try:

            df = pd.read_excel(ASSIGNMENT_FILE)

            result = df[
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
                    df["Email"]
                    .astype(str)
                    .str.strip()
                    .str.lower()
                    ==
                    email.strip().lower()
                )
                &
                (
                    df["Department"]
                    .astype(str)
                    .str.strip()
                    .str.lower()
                    ==
                    department.strip().lower()
                )
            ]

            if result.empty:

                st.error(
                    "No matching participant found."
                )

            else:

                recipient = result.iloc[0]["Assigned_To"]

                st.success(
                    f"Your Secret Santa Recipient: {recipient}"
                )

        except Exception as e:
            st.error(str(e))
