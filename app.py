import streamlit as st
import pandas as pd
import os
import base64

# ----------------------------
# CONFIG
# ----------------------------

ASSIGNMENT_FILE = "data/assignments.xlsx"
GIF_FILE = "assets/christmas.gif"

st.set_page_config(
    page_title="Secret Santa 2026",
    page_icon="??",
    layout="centered"
)

# ----------------------------
# BACKGROUND GIF
# ----------------------------

def add_bg_gif():
    try:
        with open(GIF_FILE, "rb") as file:
            data = file.read()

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
                visibility: hidden;
            }}

            footer {{
                visibility: hidden;
            }}

            header {{
                visibility: hidden;
            }}

            [data-testid="stToolbar"] {{
                display: none;
            }}

            /* Dark glass card */

            .glass {{
                background: rgba(0, 0, 0, 0.60);
                padding: 25px;
                border-radius: 20px;
                backdrop-filter: blur(8px);
            }}

            h1, h2, h3, p, label {{
                color: white !important;
            }}

            </style>
            """,
            unsafe_allow_html=True
        )

    except Exception as e:
        st.error(f"Background GIF error: {e}")

add_bg_gif()

# ----------------------------
# TITLE
# ----------------------------

st.markdown(
    """
    <div class="glass">
        <h1 style="text-align:center;color:white;">
        ?? Secret Santa 2026 ??
        </h1>

        <p style="text-align:center;color:white;">
        Enter your Name, Email ID and Department
        to reveal your Secret Santa assignment.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# ----------------------------
# INPUTS
# ----------------------------

name = st.text_input("?? Name")

email = st.text_input("?? Email ID")

department = st.text_input("?? Department")

# ----------------------------
# REVEAL
# ----------------------------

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
                    "No participant found. Please verify your details."
                )

            else:

                recipient = result.iloc[0]["Assigned_To"]

                st.markdown(
                    f"""
                    <div class="glass">
                        <h2 style="text-align:center;">
                        ?? Your Secret Santa Recipient
                        </h2>

                        <h1 style="text-align:center;color:#FFD700;">
                        {recipient}
                        </h1>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        except Exception as e:
            st.error(str(e))