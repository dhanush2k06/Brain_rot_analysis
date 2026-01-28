import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from brain_rot_model import train_model, predict_brain_rot

st.set_page_config(page_title="Brain Rot AI Dashboard", layout="wide")

st.title("🧠 Brain Rot Prediction Dashboard")
st.caption("Predicting cognitive overload from digital behavior")

# Load data
df = pd.read_csv("user_activity.csv")

# Sidebar input
st.sidebar.header("📊 User Activity Input")
screen_time = st.sidebar.slider("Daily Screen Time (hours)", 0.0, 12.0, 5.0)
short_form = st.sidebar.slider("Short-form Content (minutes)", 0, 300, 60)
late_night = st.sidebar.selectbox("Late Night Usage", [0, 1])
app_switches = st.sidebar.slider("App Switches per Day", 0, 200, 50)
edu_minutes = st.sidebar.slider("Educational Content (minutes)", 0, 300, 60)
sleep_hours = st.sidebar.slider("Sleep Hours", 0.0, 10.0, 6.0)

input_data = [
    screen_time,
    short_form,
    late_night,
    app_switches,
    edu_minutes,
    sleep_hours
]

# Train model
model = train_model()
score = predict_brain_rot(model, input_data)

# Brain rot rating
if score < 35:
    status = "🟢 Low Risk"
elif score < 65:
    status = "🟡 Moderate Risk"
else:
    status = "🔴 High Risk"

# Display score
st.metric("Brain Rot Score", score, status)

# Explanation
st.subheader("🔍 AI Insight")
st.write("Higher short-form content, late-night usage, and frequent app switching increase brain rot risk.")

# Activity charts
st.subheader("📈 User Activity Overview")
fig, ax = plt.subplots()
df.mean().plot(kind="bar", ax=ax)
ax.set_ylabel("Average Value")
st.pyplot(fig)

# Alternate activity suggestion
st.subheader("🌱 Suggested Alternate Activity")
if score > 65:
    st.warning("Take a 5-minute phone-free walk or stretch your body.")
elif score > 35:
    st.info("Try reading or doing a creative activity for 10 minutes.")
else:
    st.success("You're doing great! Maintain balanced digital habits.")

st.caption("⚠ Educational project — Not a medical diagnosis")
