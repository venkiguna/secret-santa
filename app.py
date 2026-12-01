import streamlit as st
import pandas as pd
import os
import base64

FILE = "data/assignments.xlsx"
GIF_FILE = "assets/christmas.gif"


# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Secret Santa 2026",
    page_icon="??",
    layout="centered"
)


# -----------------------------
# BACKGROUND GIF
# -----------------------------
def set_gif_background(gif_path):
    if os.path.exists(gif_path):
        with open(gif_path, "rb") as f:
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

            .glass-card {{
                background: rgba(0, 0, 0, 0.65);
                padding: 30px;
                border-radius: 20px;
                color: white;
                backdrop-filter: blur(8px);
            }}

            </style>
            """,
            unsafe_allow_html=True,
        )


set_gif_background(GIF_FILE)


# -----------------------------
# MAIN UI
# -----------------------------
st.markdown(
    """
    <div class="glass-card">
    <h1 style="text-align:center;color:white;">
    ?? Secret Santa 2026 ??
    </h1>

    <p style="text-align:center;color:white;font-size:18px;">
    Enter your Name and NTBI ID to reveal your Secret Santa assignment.
    </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")

name = st.text_input("?? Enter Name")
ntbi = st.text_input("?? Enter NTBI ID")


# -----------------------------
# REVEAL BUTTON
# -----------------------------
if st.button("?? Reveal My Assignment"):

    if not name.strip() or not ntbi.strip():
        st.warning("Please enter both Name and NTBI ID.")

    elif not os.path.exists(FILE):
        st.error("Assignment file not found.")

    else:

        try:
            df = pd.read_excel(FILE)

            required_columns = [
                "Name",
                "NTBI",
                "Assigned_To"
            ]

            missing = [
                col for col in required_columns
                if col not in df.columns
            ]

            if missing:
                st.error(
                    f"Missing column(s): {', '.join(missing)}"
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
                        df["NTBI"]
                        .astype(str)
                        .str.strip()
                        ==
                        ntbi.strip()
                    )
                ]

                if result.empty:

                    st.error(
                        "No matching record found. "
                        "Please verify your Name and NTBI ID."
                    )

                else:

                    receiver = result.iloc[0]["Assigned_To"]

                    st.success("?? Assignment Found!")

                    st.markdown(
                        f"""
                        <div class="glass-card">
                            <h2 style="text-align:center;color:#FFD700;">
                            ?? Your Secret Santa is
                            </h2>

                            <h1 style="text-align:center;color:white;">
                            {receiver}
                            </h1>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

        except Exception as e:
            st.error(f"Error: {e}")