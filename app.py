import streamlit as st
import pandas as pd
import base64
import os

# -----------------------------
# CONFIG
# -----------------------------
ASSIGNMENT_FILE = "data/assignments.xlsx"
GIF_FILE = "assets/christmas.gif"

st.set_page_config(
    page_title="Secret Santa 2026",
    layout="centered"
)


# -----------------------------
# BACKGROUND GIF
# -----------------------------
def set_background():
    try:
        with open(GIF_FILE, "rb") as f:
            data = f.read()

        b64 = base64.b64encode(data).decode()

        st.markdown(
            f"""
            <style>

            .stApp {{
                background: url("data:image/gif;base64,{b64}");
                background-size: cover;
                background-position: center;
                background-repeat: no-repeat;
                background-attachment: fixed;
            }}

            header {{
                visibility: hidden;
            }}

            footer {{
                visibility: hidden;
            }}

            #MainMenu {{
                visibility: hidden;
            }}

            [data-testid="stToolbar"] {{
                display: none;
            }}

            .glass-card {{
                background: rgba(0,0,0,0.65);
                padding: 25px;
                border-radius: 15px;
                margin-bottom: 20px;
            }}

            .glass-card h1 {{
                color: white;
                text-align: center;
            }}

            .glass-card p {{
                color: white;
                text-align: center;
                font-size: 18px;
            }}

            </style>
            """,
            unsafe_allow_html=True,
        )

    except Exception as e:
        st.error(f"Unable to load GIF: {e}")


set_background()

# -----------------------------
# HEADER
# -----------------------------

st.markdown(
    """
    <div class="glass-card">
        <h1>Secret Santa 2026</h1>
        <p>
        Enter your Name, Email ID and Department
        to reveal your Secret Santa assignment.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# INPUTS
# -----------------------------

name = st.text_input("Name")

email = st.text_input("Email ID")

department = st.text_input("Department")

# -----------------------------
# BUTTON
# -----------------------------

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

            required_columns = [
                "Name",
                "Email",
                "Department",
                "Assigned_To"
            ]

            missing = [
                col
                for col in required_columns
                if col not in df.columns
            ]

            if missing:
                st.error(
                    f"Missing columns: {', '.join(missing)}"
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
                        "No matching participant found."
                    )

                else:

                    recipient = result.iloc[0]["Assigned_To"]

                    st.markdown(
                        f"""
                        <div class="glass-card">
                            <h1>
                                Your Secret Santa Recipient
                            </h1>

                            <h1 style="
                                color:#FFD700;
                                font-size:48px;
                            ">
                                {recipient}
                            </h1>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

        except Exception as e:
            st.error(str(e))