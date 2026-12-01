import streamlit as st
import pandas as pd
import os
import base64

# --------------------------
# CONFIG
# --------------------------

ASSIGNMENT_FILE = "data/assignments.xlsx"
GIF_FILE = "assets/christmas.gif"

st.set_page_config(
    page_title="Secret Santa 2026",
    layout="centered"
)

# --------------------------
# BACKGROUND GIF
# --------------------------

def add_bg_gif():

    if not os.path.exists(GIF_FILE):
        st.error(f"GIF not found: {GIF_FILE}")
        return

    with open(GIF_FILE, "rb") as file:
        contents = file.read()

    data_url = base64.b64encode(contents).decode("utf-8")

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image: url("data:image/gif;base64,{data_url}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        #MainMenu {{
            visibility: hidden;
        }}

        footer {{
            visibility: hidden;
        }}

        header {{
            visibility: hidden;
        }}

        [data-testid="stToolbar"] {{
            display:none;
        }}

        /* Main glass card */

        .glass {{
            background: rgba(0,0,0,0.65);
            padding: 25px;
            border-radius: 20px;
            margin-bottom: 20px;
            backdrop-filter: blur(8px);
        }}

        /* Labels */

        .stTextInput label {{
            color: white !important;
            font-size: 22px !important;
            font-weight: 700 !important;
            text-shadow: 2px 2px 4px black !important;
        }}

        /* Input Boxes */

        .stTextInput input {{
            background: rgba(0,0,0,0.75) !important;
            color: white !important;
            border: 2px solid white !important;
            border-radius: 12px !important;
            font-size: 18px !important;
            font-weight: bold !important;
        }}

        /* Placeholder */

        .stTextInput input::placeholder {{
            color: #dddddd !important;
        }}

        /* Button */

        .stButton button {{
            background-color: #d62828 !important;
            color: white !important;
            font-size: 18px !important;
            font-weight: bold !important;
            border-radius: 10px !important;
            border: 2px solid white !important;
            padding: 10px 20px !important;
        }}

        .stButton button:hover {{
            background-color: #ff4d4d !important;
        }}

        </style>
        """,
        unsafe_allow_html=True,
    )

add_bg_gif()

# --------------------------
# HEADER
# --------------------------

st.markdown(
    """
    <div class="glass">
        <h1 style="
            color:white;
            text-align:center;
            font-size:52px;
            margin-bottom:15px;
        ">
            ?? Secret Santa 2026 ??
        </h1>

        <p style="
            color:white;
            text-align:center;
            font-size:22px;
            font-weight:600;
        ">
            Enter your Name, Email ID and Department
            to reveal your Secret Santa assignment.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------
# INPUTS
# --------------------------

st.markdown(
    "<h3 style='color:white;'>?? NAME</h3>",
    unsafe_allow_html=True
)
name = st.text_input("", key="name")

st.markdown(
    "<h3 style='color:white;'>?? EMAIL ID</h3>",
    unsafe_allow_html=True
)
email = st.text_input("", key="email")

st.markdown(
    "<h3 style='color:white;'>?? DEPARTMENT</h3>",
    unsafe_allow_html=True
)
department = st.text_input("", key="department")

# --------------------------
# BUTTON
# --------------------------

if st.button("?? Reveal My Assignment"):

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

                st.markdown(
                    f"""
                    <div class="glass">
                        <h2 style="
                            color:#FFD700;
                            text-align:center;
                        ">
                            Your Secret Santa Recipient
                        </h2>

                        <h1 style="
                            color:white;
                            text-align:center;
                            font-size:60px;
                        ">
                            {recipient}
                        </h1>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        except Exception as e:
            st.error(str(e))