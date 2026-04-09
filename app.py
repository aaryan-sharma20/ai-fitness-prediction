import streamlit as st

st.set_page_config(
    page_title="FitAI Fitness Predictor",   
    page_icon="💪",
    layout="wide"
)

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg,#0f172a,#020617);
    color: white;
}

h1,h2,h3,h4 {
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #020617;
}

button {
    border-radius: 10px !important;
}

</style>
""", unsafe_allow_html=True)

import sqlite3
import joblib
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from utils import show_footer

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- LOGIN FUNCTIONS ----------------- #

def create_user(username, password):
    conn = sqlite3.connect("fitai_users.db")    
    cursor = conn.cursor()

    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))

    conn.commit()
    conn.close()


def login_user(username, password):
    conn = sqlite3.connect("fitai_users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    result = cursor.fetchone()

    conn.close()
    return result

# ---------------- LOGIN FUNCTIONS ----------------- #

# ---------------- Progress Functions --------------- #

def add_progress(username, date, weight):
    conn = sqlite3.connect("fitai_users.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO progress (username, date, weight) VALUES (?, ?, ?)",
        (username, date, weight)
    )

    conn.commit()
    conn.close()


def get_progress(username):
    conn = sqlite3.connect("fitai_users.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT date, weight FROM progress WHERE username=?",
        (username,)
    )

    data = cursor.fetchall()
    conn.close()

    return data

# ---------------- Progress Functions --------------- #

# Load trained model
model = joblib.load("model.pkl")

# -------- LOGIN PAGE -------- #

st.title("FitAI Login")

menu = ["Login", "Signup"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Signup":
    st.subheader("Create New Account")

    new_user = st.text_input("Username")
    new_password = st.text_input("Password", type="password")

    if st.button("Signup"):
        create_user(new_user, new_password)
        st.success("Account created successfully!")

elif choice == "Login":
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        result = login_user(username, password)

        if result:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success("Login successful!")

            st.sidebar.markdown("## 💪 FitAI")
            st.sidebar.write(f"Welcome **{st.session_state.username}**")
            st.sidebar.markdown("---")
        else:
            st.error("Invalid username or password")

# -------- LOGIN PAGE -------- #

show_footer()