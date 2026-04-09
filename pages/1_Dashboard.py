import streamlit as st
import joblib
import matplotlib.pyplot as plt
import sqlite3
import pandas as pd

from app import add_progress, get_progress

# Block page if user not logged in
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login from the main page first.")
    st.stop()

st.markdown("""
<style>
.hero {
    padding: 40px;
    border-radius: 15px;
    background: linear-gradient(135deg,#1e3a8a,#020617);
    text-align:center;
    margin-bottom:30px;
}
.hero h1 {
    font-size:48px;
}
.hero p {
    font-size:20px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
.fade-in {
    animation: fadeIn 1.2s ease-in;
}

@keyframes fadeIn {
    from {
        opacity:0;
        transform: translateY(25px);
    }
    to {
        opacity:1;
        transform: translateY(0);
    }
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero fade-in">
<h1>💪 FitAI Dashboard</h1>
<p>Your Smart AI Fitness Assistant</p>
<p>Train smarter • Eat better • Track progress</p>
</div>
""", unsafe_allow_html=True)

# Logout button
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.experimental_rerun()

# Load ML model
model = joblib.load("model.pkl")

st.image(
"https://images.unsplash.com/photo-1517836357463-d25dfeac3438",
width=1200
)

st.markdown("""
<style>
.feature-card {
    padding:20px;
    border-radius:15px;
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    text-align:center;
    transition:0.3s;
}

.feature-card:hover {
    transform: translateY(-10px) scale(1.05);
    background: rgba(255,255,255,0.1);
    box-shadow: 0px 15px 40px rgba(0,0,0,0.5);
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
.feature-card {
    padding:15px;
    border-radius:15px;
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    text-align:center;
    transition:0.3s;
}

.feature-card:hover {
    transform: scale(1.05);
    background: rgba(255,255,255,0.1);
}
</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.image(
        "https://images.unsplash.com/photo-1599058917212-d750089bc07e",
        width=350
    )

    st.markdown("""
    <div class="feature-card">
    <h3>🏋 Workout AI</h3>
    <p>Get AI powered workout recommendations</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.image(
        "https://images.unsplash.com/photo-1490645935967-10de6ba17061",
        width=350
    )

    st.markdown("""
    <div class="feature-card">
    <h3>🥗 Diet Planner</h3>
    <p>Generate personalized diet plans</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.image(
        "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b",
        width=350
    )

    st.markdown("""
    <div class="feature-card">
    <h3>📊 Fitness Score</h3>
    <p>Track your overall health score</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown(
    "<h3 style='text-align: center;'>AI Powered Fitness Planner</h3>",
    unsafe_allow_html=True
)
st.markdown("---")

st.markdown("### Personal Fitness Calculator")
st.write("Enter your details to calculate calories, BMI and weight progress.")

st.markdown(
    """
    <style>
    .stMetric {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #ddd;
    }
    </style>
    """,
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

# User Inputs
with col1:
    st.subheader("Enter Your Details")

    age = st.number_input("Age", min_value=10, max_value=100)
    height = st.number_input("Height (cm)", min_value=100, max_value=250)
    weight = st.number_input("Weight (kg)", min_value=30, max_value=200)
    target_weight = st.number_input("Target Weight (kg)", min_value=30, max_value=200)

    activity = st.selectbox(
        "Activity Level",
        [1, 2, 3],
        format_func=lambda x: {1: "Low", 2: "Moderate", 3: "High"}[x]
    )

    goal = st.selectbox(
        "Fitness Goal",
        ["Fat Loss", "Maintain Weight", "Muscle Gain"]
    )

    calculate = st.button("Calculate Fitness Stats")

with col2:
    st.subheader("")

st.subheader("Result")

if calculate:

    # Calorie prediction
    prediction = model.predict([[age, height, weight, activity]])
    calories = prediction[0]

    import time

    metric1, metric2, metric3 = st.columns(3)

    calorie_display = metric1.empty()
    bmi_display = metric2.empty()
    score_display = metric3.empty()

    # animate calories
    for i in range(0, int(calories)+1, 50):
        calorie_display.metric("Calories Needed", f"{i} kcal")
        time.sleep(0.01)

    # animate BMI
    bmi = weight / ((height/100)**2)

    for i in range(0, int(bmi)+1):
        bmi_display.metric("BMI", f"{i}")
        time.sleep(0.02)

    # animate fitness score
    score = int(100 - abs(22 - bmi)*3)

    for i in range(0, score+1):
        score_display.metric("Fitness Score", f"{i}")
        time.sleep(0.02)

    # Adjust calories based on goal
    if goal == "Fat Loss":
        calories -= 300
    elif goal == "Muscle Gain":
        calories += 300

    # BMI calculation
    height_m = height / 100
    bmi = weight / (height_m ** 2)

    # BMI category
    if bmi < 18.5:
        category = "Underweight"
        diet = "Increase calorie intake and add protein-rich foods."
    elif bmi < 25:
        category = "Normal Weight"
        diet = "Maintain balanced diet with proteins, carbs, and healthy fats."
    elif bmi < 30:
        category = "Overweight"
        diet = "Reduce calories slightly and increase physical activity."
    else:
        category = "Obese"
        diet = "Focus on calorie deficit, cardio exercise, and high-protein meals."

    # Display results
    st.metric("🔥 Recommended Calories", f"{int(calories)} kcal")
    st.metric("📊 BMI", f"{bmi:.2f}")

    # Protein recommendation
    protein = weight * 1.8
    st.metric("💪 Recommended Daily Protein", f"{int(protein)} g")

    # Color-coded BMI category
    if category == "Normal Weight":
        st.success(f"BMI Category: {category}")
    elif category == "Overweight":
        st.warning(f"BMI Category: {category}")
    else:
        st.error(f"BMI Category: {category}")

    st.write(f"💡 Diet Suggestion: {diet}")


    # WORKOUT RECOMMENDATION
    st.markdown("### 🏋️ Workout Recommendation")

    if goal == "Fat Loss":
        st.write("Recommended Workout Plan:")
        st.write("• 30–40 minutes of cardio (running, cycling, skipping)")
        st.write("• HIIT workouts 3–4 times per week")
        st.write("• Full body strength training")
        st.write("• Daily step goal: 8,000–10,000 steps")

    elif goal == "Muscle Gain":
        st.write("Recommended Workout Plan:")
        st.write("• Strength training 4–5 days per week")
        st.write("• Focus on compound exercises (squats, deadlifts, bench press)")
        st.write("• Progressive overload training")
        st.write("• Rest days for muscle recovery")

    else:
        st.write("Recommended Workout Plan:")
        st.write("• Balanced training routine")
        st.write("• 2–3 days strength training")
        st.write("• 2–3 days light cardio")
        st.write("• Stretching and mobility exercises")

    # Fitness tips section
    st.markdown("### 🏋️ Fitness Tips")

    st.write("• Stay hydrated throughout the day.")
    st.write("• Maintain a consistent workout routine.")
    st.write("• Include strength training at least 3 times per week.")
    st.write("• Eat balanced meals with protein, carbs, and healthy fats.")
    st.write("• Get 7–8 hours of quality sleep every night.")

    # Estimate time to reach target weight
    weight_difference = abs(target_weight - weight)

    if goal == "Fat Loss":
        weekly_change = 0.3
    elif goal == "Muscle Gain":
        weekly_change = 0.2
    else:
        weekly_change = 0

    if weekly_change > 0:
        weeks_needed = weight_difference / weekly_change
        st.markdown("### ⏳ Estimated Time to Reach Target Weight")
        st.write(f"Approximately **{int(weeks_needed)} weeks** to reach {target_weight} kg.")
    else:
        st.write("You selected Maintain Weight, so no weight change is estimated.")

    # Macronutrient breakdown
    st.markdown("### Daily Macronutrient Targets")

    carbs = calories * 0.40 / 4
    protein_macro = calories * 0.30 / 4
    fat = calories * 0.30 / 9

    st.metric("🍞 Carbohydrates", f"{int(carbs)} g")
    st.metric("🥩 Protein", f"{int(protein_macro)} g")
    st.metric("🥑 Fat", f"{int(fat)} g")

    # Macronutrient distribution chart
    labels = ['Carbs', 'Protein', 'Fat']
    values = [carbs, protein_macro, fat]

    fig2, ax2 = plt.subplots()

    ax2.pie(values, labels=labels, autopct='%1.1f%%')
    ax2.set_title("Macronutrient Distribution")

    st.pyplot(fig2)
    
    # Weight progress prediction graph
    weeks = list(range(12))
    weights = []

    current_weight = weight

    for w in weeks:
        if goal == "Fat Loss":
            current_weight -= 0.3
        elif goal == "Muscle Gain":
            current_weight += 0.2

        weights.append(current_weight)

    # Plot graph
    fig, ax = plt.subplots()

    ax.plot(weeks, weights, marker='o')

    ax.set_xlabel("Weeks")
    ax.set_ylabel("Expected Weight (kg)")
    ax.set_title("Expected Weight Progress Over 12 Weeks")

    ax.grid(True)

    st.pyplot(fig)


    # Create fitness report text
    report = f"""
    Fitness Report
    -------------------------

    Age: {age}
    Height: {height} cm
    Weight: {weight} kg
    Activity Level: {activity}
    Fitness Goal: {goal}

    Recommended Calories: {int(calories)} kcal
    BMI: {bmi:.2f}
    BMI Category: {category}

    Diet Suggestion:
    {diet}
    """

    # Download report button
    st.download_button(
        label="Download Fitness Report",
        data=report,
        file_name="fitness_report.txt",
        mime="text/plain"
    )

    # Reset button
    if st.button("🔄 Reset Inputs", key="reset_inputs_dashboard"):
        st.experimental_rerun()

st.markdown("---")

st.markdown(
    "<p style='text-align: center;'>Developed by Aaryan Sharma & MD Sameer | B.Tech AI & ML Mini Project</p>",
    unsafe_allow_html=True
)