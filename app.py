
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path


# ----------------------------------
# 1. Page Configuration
# ----------------------------------

st.set_page_config(
    page_title="Student Placement Predictor",
    page_icon="🎓",
    layout="centered"
)


# ----------------------------------
# 2. Load Trained Model
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "placement_model.pkl"

model = joblib.load(MODEL_PATH)


# ----------------------------------
# 3. Application Title
# ----------------------------------

st.title("🎓 Student Placement Predictor")

st.write(
    "Enter your academic details, skills and achievements "
    "to get an estimated placement prediction."
)

st.divider()


# ----------------------------------
# 4. Student Input Form
# ----------------------------------

st.subheader("📚 Academic Information")

with st.form("placement_form"):

    cgpa = st.number_input(
        "Current CGPA",
        min_value=0.0,
        max_value=10.0,
        value=7.5,
        step=0.1,
        help="Enter your current cumulative grade point average."
    )

    ssc = st.number_input(
        "Class 10th Percentage",
        min_value=0.0,
        max_value=100.0,
        value=75.0,
        step=0.5
    )

    hsc = st.number_input(
        "Class 12th Percentage",
        min_value=0.0,
        max_value=100.0,
        value=75.0,
        step=0.5
    )

    aptitude = st.number_input(
        "Aptitude Assessment Score",
        min_value=0,
        max_value=100,
        value=70
    )

    st.divider()

    st.subheader("💻 Skills & Experience")

    internships = st.number_input(
        "Internships Completed",
        min_value=0,
        max_value=20,
        value=0,
        step=1
    )

    projects = st.number_input(
        "Number of Projects",
        min_value=0,
        max_value=20,
        value=1,
        step=1
    )

    workshops = st.number_input(
        "Workshops & Certifications",
        min_value=0,
        max_value=20,
        value=0,
        step=1
    )

    soft_skills = st.slider(
        "Soft Skills Rating",
        min_value=1.0,
        max_value=5.0,
        value=3.5,
        step=0.1
    )

    st.divider()

    st.subheader("🌟 Additional Activities")

    extracurricular = st.selectbox(
        "Do you participate in extracurricular activities?",
        ["Yes", "No"]
    )

    placement_training = st.selectbox(
        "Have you attended placement training?",
        ["Yes", "No"]
    )

    submit = st.form_submit_button(
        "Predict Placement",
        use_container_width=True
    )


# ----------------------------------
# 5. Prediction
# ----------------------------------

if submit:

    # Convert categorical values into numerical values
    extracurricular_encoded = 1 if extracurricular == "Yes" else 0

    training_encoded = 1 if placement_training == "Yes" else 0


    # Create input DataFrame
    input_data = pd.DataFrame([{
        "CGPA": cgpa,
        "Internships": internships,
        "Projects": projects,
        "Workshops/Certifications": workshops,
        "AptitudeTestScore": aptitude,
        "SoftSkillsRating": soft_skills,
        "ExtracurricularActivities": extracurricular_encoded,
        "PlacementTraining": training_encoded,
        "SSC_Marks": ssc,
        "HSC_Marks": hsc
    }])


    # Generate prediction
    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0]

    # Find probability corresponding to class 1
    positive_class_index = list(model.classes_).index(1)

    placement_probability = probability[positive_class_index] * 100


    # ----------------------------------
    # 6. Display Results
    # ----------------------------------

    st.divider()
    st.subheader("📊 Prediction Results")

    if prediction == 1:

        st.success("Your predicted placement status: Placed")

    else:

        st.warning("Your predicted placement status: Not Placed")

    st.metric(
        label="Estimated Placement Probability",
        value=f"{placement_probability:.2f}%"
    )

    st.progress(float(placement_probability / 100))

    st.caption(
        "This probability is a model-generated estimate based on "
        "the dataset. It is not a guarantee of placement."
    )
