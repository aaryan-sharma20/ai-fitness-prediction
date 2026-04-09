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

st.title("💪 AI Fitness Score")

st.image(
"https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b",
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

# load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

if st.button("Calculate Fitness Score"):

    # predict calories
    data = np.array([[age, height, weight, activity]])
    calories = int(model.predict(data)[0])

    # BMI calculation
    height_m = height / 100
    bmi = weight / (height_m ** 2)

    # BMI score
    if bmi < 18.5:
        bmi_score = 15
    elif bmi < 25:
        bmi_score = 35
    elif bmi < 30:
        bmi_score = 25
    else:
        bmi_score = 15

    # activity score
    activity_score = activity * 20

    # calorie score
    if calories < 2000:
        calorie_score = 20
    elif calories < 2600:
        calorie_score = 25
    else:
        calorie_score = 20

    fitness_score = bmi_score + activity_score + calorie_score

    st.subheader("📊 Your Fitness Report")

    st.write(f"BMI: {round(bmi,2)}")
    st.write(f"Recommended Calories: {calories} kcal")

    st.success(f"🏆 Fitness Score: {fitness_score} / 100")

    if fitness_score >= 80:
        st.write("Status: Excellent Fitness")
    elif fitness_score >= 60:
        st.write("Status: Good Fitness")
    elif fitness_score >= 40:
        st.write("Status: Average Fitness")
    else:
        st.write("Status: Needs Improvement")

show_footer()        