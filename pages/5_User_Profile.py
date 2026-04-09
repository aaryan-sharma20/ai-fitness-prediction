import streamlit as st
import sqlite3
import sys
import os

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login from the main page first.")
    st.stop()

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from utils import show_footer

st.title("👤 User Profile")

conn = sqlite3.connect("fitai_users.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS profile(
username TEXT,
age INTEGER,
height REAL,
weight REAL,
activity INTEGER,
goal TEXT
)
""")

username = st.text_input("Username")

age = st.number_input("Age", 15, 60)
height = st.number_input("Height (cm)", 140, 210)
weight = st.number_input("Weight (kg)", 40, 120)

activity = st.selectbox(
    "Activity Level",
    [1,2,3],
    format_func=lambda x:{
        1:"Low Activity",
        2:"Moderate Activity",
        3:"High Activity"
    }[x]
)

goal = st.selectbox(
    "Fitness Goal",
    ["Fat Loss","Muscle Gain","Maintenance"]
)

if st.button("Save Profile"):

    cursor.execute(
        "INSERT INTO profile VALUES(?,?,?,?,?,?)",
        (username, age, height, weight, activity, goal)
    )

    conn.commit()

    st.success("Profile saved successfully!")

show_footer()    