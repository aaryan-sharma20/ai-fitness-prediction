import sqlite3

def load_profile(username):

    conn = sqlite3.connect("fitai_users.db", check_same_thread=False)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT age,height,weight,activity,goal FROM profile WHERE username=?",
        (username,)
    )

    result = cursor.fetchone()

    return result

def show_footer():
    import streamlit as st

    st.markdown("---")

    st.markdown(
        "<div style='text-align:center; font-size:14px;'>"
        "Developed by <b>Aaryan Sharma</b> & <b>MD Sameer</b> | "
        "B.Tech AI & ML Mini Project"
        "</div>",
        unsafe_allow_html=True
    )