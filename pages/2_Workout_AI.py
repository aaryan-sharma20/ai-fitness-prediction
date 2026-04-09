import streamlit as st
import pickle
import numpy as np
import sys
import os

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login from the main page first.")
    st.stop()

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from utils import load_profile, show_footer

st.title("🏋 AI Workout Recommendation")

st.image(
"https://images.unsplash.com/photo-1599058917212-d750089bc07e",
width=1200
)

username = st.text_input("Enter your username to load profile")

profile = load_profile(username)

if profile:
    age, height, weight, activity, goal = profile

    st.success("Profile Loaded Successfully")

    st.subheader("Loaded Profile")

    st.write(f"Age: {age}")
    st.write(f"Height: {height} cm")
    st.write(f"Weight: {weight} kg")
    st.write(f"Activity Level: {activity}")
    st.write(f"Goal: {goal}")

# Load trained ML model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)  

if st.button("Generate Workout Plan"):

    if profile:

        data = np.array([[age, height, weight, activity]])

        calories = int(model.predict(data)[0])

        st.success(f"Recommended Daily Calories: {calories} kcal")

        st.subheader("Suggested Workout Plan")

        if goal == "Fat Loss":
            st.write("• Running – 20 minutes")
            st.write("• Jump Rope – 10 minutes")
            st.write("• Push-ups – 3 × 12")
            st.write("• Squats – 3 × 15")

        elif goal == "Muscle Gain":
            st.write("• Bench Press – 4 × 8")
            st.write("• Pull-ups – 4 × 8")
            st.write("• Squats – 4 × 10")
            st.write("• Shoulder Press – 3 × 10")

        else:
            st.write("• Brisk Walking – 20 minutes")
            st.write("• Push-ups – 3 × 10")
            st.write("• Bodyweight Squats – 3 × 12")
            st.write("• Plank – 3 × 30 sec")

    else:
        st.error("Please load your profile first")

show_footer()        