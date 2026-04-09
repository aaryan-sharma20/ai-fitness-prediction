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

st.title("🥗 AI Diet Planner")

st.image(
"https://images.unsplash.com/photo-1490645935967-10de6ba17061",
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

# load trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

if st.button("Generate Diet Plan"):

    data = np.array([[age, height, weight, activity]])
    calories = int(model.predict(data)[0])

    st.success(f"Recommended Daily Calories: {calories} kcal")

    st.subheader("Suggested Diet Plan")

    if goal == "Fat Loss":

        st.write("Breakfast")
        st.write("- Oats with milk")
        st.write("- 1 fruit")

        st.write("Lunch")
        st.write("- 2 roti")
        st.write("- Dal")
        st.write("- Mixed vegetables")

        st.write("Dinner")
        st.write("- Paneer bhurji")
        st.write("- 1 roti")

    elif goal == "Muscle Gain":

        st.write("Breakfast")
        st.write("- Oats with milk")
        st.write("- Peanut butter toast")

        st.write("Lunch")
        st.write("- 3 roti")
        st.write("- Paneer curry")
        st.write("- Dal")

        st.write("Dinner")
        st.write("- Rice")
        st.write("- Paneer / Soybean")

    else:

        st.write("Breakfast")
        st.write("- Poha / Upma")
        st.write("- Fruit")

        st.write("Lunch")
        st.write("- 2 roti")
        st.write("- Dal")
        st.write("- Vegetables")

        st.write("Dinner")
        st.write("- Light khichdi")
        st.write("- Salad")

show_footer()        

