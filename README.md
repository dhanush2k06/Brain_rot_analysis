# 🧠 Brain Rot AI Dashboard

An AI-powered data science project that predicts a user's **Brain Rot Score** based on their digital behavior and provides personalized insights to encourage healthier technology habits.

> ⚠️ This is an educational project and **not a medical diagnosis tool**.

---

## 📌 Project Overview

Excessive screen time, endless short-form content, poor sleep, and constant app switching can negatively affect focus and cognitive well-being.

This project uses Machine Learning to estimate a **Brain Rot Score** from user activity patterns and presents the results through an interactive Streamlit dashboard.

---

## ✨ Features

- 🎯 Predict Brain Rot Score using Machine Learning
- 📊 Interactive Streamlit Dashboard
- 📈 Compare user habits with average digital behavior
- 🌱 Personalized wellness recommendations
- 🔍 Explainable AI insights
- ⚡ Real-time prediction

---

## 🖥 Dashboard Preview

The dashboard includes:

- Brain Rot Score
- Risk Level
- AI Explanation
- User vs Average Activity Comparison
- Personalized Healthy Habit Suggestions

---

## 🧠 Machine Learning Model

Algorithm Used:

- Random Forest Regressor

Input Features:

- Daily Screen Time
- Short-form Content Consumption
- Late Night Usage
- App Switches
- Educational Content Consumption
- Sleep Hours

Output:

- Brain Rot Score (0–100)

Risk Levels:

| Score | Risk |
|--------|------|
| 0–34 | 🟢 Low Risk |
| 35–64 | 🟡 Moderate Risk |
| 65–100 | 🔴 High Risk |

---

## 📂 Project Structure

```
Brain-Rot-AI/
│
├── app.py
├── brain_rot_model.py
├── user_activity.csv
├── requirements.txt
└── README.md
```

---

## 🛠 Tech Stack

### Programming

- Python

### Libraries

- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib

### Machine Learning

- Random Forest Regression

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/brain-rot-ai.git
```

Move into the project

```bash
cd brain-rot-ai
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📊 Workflow

```
User Activity
      │
      ▼
Feature Input
      │
      ▼
Random Forest Model
      │
      ▼
Brain Rot Score
      │
      ▼
Risk Assessment
      │
      ▼
Dashboard Visualization
      │
      ▼
Healthy Habit Suggestions
```

---

## 📈 Dataset

The project uses user digital activity attributes including:

- Screen Time
- Short-form Content Minutes
- Late Night Usage
- App Switching Frequency
- Educational Content Minutes
- Sleep Hours

The current implementation demonstrates the concept using a small synthetic training dataset together with a sample activity dataset for visualization.

---

## 🎯 Future Improvements

- Train using real-world behavioral datasets
- Deep Learning-based prediction
- Personalized AI chatbot
- Weekly and Monthly reports
- User authentication
- Cloud deployment
- Mobile application
- Wearable device integration
- Cognitive health trend analysis

---

## 📚 Learning Outcomes

This project demonstrates:

- Data Preprocessing
- Machine Learning
- Feature Engineering
- Data Visualization
- Interactive Dashboard Development
- AI Explainability
- Model Deployment using Streamlit

---

## 👨‍💻 Author

**Dhanush H**

Aspiring Data Analyst | AI Enthusiast | Python Developer

---

## 📜 License

This project is developed for educational and portfolio purposes.

---

⭐ If you found this project interesting, consider giving it a Star!
