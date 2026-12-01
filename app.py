import streamlit as st
import pandas as pd
import os
import base64

# ==================================================
# CONFIGURATION
# ==================================================

ASSIGNMENT_FILE = "data/assignments.xlsx"
GIF_FILE = "assets/christmas.gif"

st.set_page_config(
    page_title="Let the Magic Begin: Secret Santa Lucky Draw",
    layout="centered"
)

# ==================================================
# BACKGROUND GIF
# ==================================================

def add_bg_gif():

    if not os.path.exists(GIF_FILE):
        st.error(f"Background GIF not found: {GIF_FILE}")
        return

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

        /* Main Title */

        .main-title {{
            color: white;
            text-align: center;
            font-size: 56px;
            font-weight: 900;
            margin-top: 10px;
            margin-bottom: 10px;
            text-shadow: 4px 4px 10px black;
        }}

        .sub-title {{
            color: white;
            text-align: center;
            font-size: 22px;
            font-weight: 600;
            margin-bottom: 30px;
            text-shadow: 2px 2px 6px black;
        }}

        /* Labels */

        h3 {{
            color: white !important;
            text-shadow: 2px 2px 4px black;
            margin-bottom: 5px;
        }}

        /* Input Boxes */

        .stTextInput input {{
            background-color: rgba(0,0,0,0.80) !important;
            color: white !important;
            border: 2px solid white !important;
            border-radius: 12px !important;
            font-size: 18px !important;
            font-weight: 600 !important;
        }}

        /* Button */

        .stButton button {{
            background-color: #C1121F !important;
            color: white !important;
            font-size: 20px !important;
            font-weight: bold !important;
            border-radius: 10px !important;
            border: 2px solid white !important;
            padding: 10px 25px !important;
        }}

        .stButton button:hover {{
            background-color: #E63946 !important;
        }}

        /* Result Card */

        .result-card {{
            background: rgba(0,0,0,0.75);
            padding: 25px;
            border-radius: 15px;
            margin-top: 20px;
            text-align: center;
        }}

        .result-header {{
            color: #FFD700;
            font-size: 30px;
            font-weight: bold;
            margin-bottom: 15px;
        }}

        .recipient-name {{
            color: white;
            font-size: 58px;
            font-weight: 900;
        }}

        </style>
        """,
        unsafe_allow_html=True,
    )


add_bg_gif()

# ==================================================
# TITLE
# ==================================================

st.markdown(
    """
    <div class="main-title">
        Let the Magic Begin:
        Secret Santa Lucky Draw
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="sub-title">
        Enter your details below to discover your Secret Santa recipient.
    </div>
    """,
    unsafe_allow_html=True,
)

# ==================================================
# INPUT FIELDS
# ==================================================

st.markdown("<h3>NAME</h3>", unsafe_allow_html=True)
name = st.text_input("", key="name")

st.markdown("<h3>EMAIL ID</h3>", unsafe_allow_html=True)
email = st.text_input("", key="email")

st.markdown("<h3>DEPARTMENT</h3>", unsafe_allow_html=True)
department = st.text_input("", key="department")

st.write("")

# ==================================================
# BUTTON
# ==================================================

if st.button("Reveal My Assignment"):

    if not name.strip():
        st.warning("Please enter Name")

    elif not email.strip():
        st.warning("Please enter Email ID")

    elif not department.strip():
        st.warning("Please enter Department")

    elif not os.path.exists(ASSIGNMENT_FILE):
        st.error("Assignment file not found")

    else:

        try:

            df = pd.read_excel(ASSIGNMENT_FILE)

            required_columns = [
                "Name",
                "Email",
                "Department",
                "Assigned_To"
            ]

            missing_columns = [
                col
                for col in required_columns
                if col not in df.columns
            ]

            if missing_columns:

                st.error(
                    f"Missing column(s): {', '.join(missing_columns)}"
                )

            else:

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
                        "No matching participant found. Please verify your details."
                    )

                else:

                    recipient = result.iloc[0]["Assigned_To"]

                    st.markdown(
                        f"""
                        <div class="result-card">
                            <div class="result-header">
                                Your Secret Santa Recipient
                            </div>

                            <div class="recipient-name">
                                {recipient}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

        except Exception as e:
            st.error(f"Error: {e}")
