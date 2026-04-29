import streamlit as st
import joblib
from preprocessing import prepare_input
from prediction import predict_dropout
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

features = joblib.load(os.path.join(BASE_DIR, 'model', 'features.pkl'))

st.set_page_config(
    page_title="Student Dropout Predictor",
    layout="centered"
)

st.title("🎓 Student Dropout Prediction")
st.markdown("Masukkan data mahasiswa untuk memprediksi risiko dropout.")

# Feature dictionary
gender_dict = {0: "Female", 1: "Male"}

marital_dict = {
    1: "Single",
    2: "Married",
    3: "Widower",
    4: "Divorced",
    5: "Facto Union",
    6: "Legally Separated"
}

course_dict = {
    33: "Biofuel Production Technologies",
    171: "Animation and Multimedia Design",
    8014: "Social Service (Evening)",
    9003: "Agronomy",
    9070: "Communication Design",
    9085: "Veterinary Nursing",
    9119: "Informatics Engineering",
    9130: "Equinculture",
    9147: "Management",
    9238: "Social Service",
    9254: "Tourism",
    9500: "Nursing",
    9556: "Oral Hygiene",
    9670: "Advertising and Marketing Management",
    9773: "Journalism and Communication",
    9853: "Basic Education",
    9991: "Management (Evening)"
}

application_mode_dict = {
    1: "1st Phase - General",
    2: "Ordinance 612/93",
    5: "Special (Azores)",
    7: "Other Higher Course",
    10: "Ordinance 854-B/99",
    15: "International Student",
    16: "Special (Madeira)",
    17: "2nd Phase",
    18: "3rd Phase",
    26: "Different Plan",
    27: "Other Institution",
    39: "Over 23 Years Old",
    42: "Transfer",
    43: "Change of Course",
    44: "Tech Diploma",
    51: "Change Institution/Course",
    53: "Short Cycle Diploma",
    57: "International Transfer"
}

# Input
with st.form("input_form"):

    st.subheader("Personal Information")

    gender = st.selectbox(
        "Gender",
        options=list(gender_dict.keys()),
        format_func=lambda x: gender_dict[x]
    )

    marital_status = st.selectbox(
        "Marital Status",
        options=list(marital_dict.keys()),
        format_func=lambda x: marital_dict[x]
    )

    st.subheader("Academic Information")

    course = st.selectbox(
        "Course",
        options=list(course_dict.keys()),
        format_func=lambda x: course_dict[x]
    )

    age_at_enrollment = st.number_input("Age at Enrollment", 17, 60, 20)

    application_mode = st.selectbox(
        "Application Mode",
        options=list(application_mode_dict.keys()),
        format_func=lambda x: application_mode_dict[x]
    )

    application_order = st.number_input("Application Order (0 = first choice)", 0, 9, 0)

    admission_grade = st.number_input("Admission Grade", 0.0, 200.0, 120.0)
    prev_grade = st.number_input("Previous Qualification Grade", 0.0, 200.0, 120.0)

    enrolled_sem1 = st.number_input("Enrolled Units (1st Semester)", 0, 20, 10)
    approved_sem1 = st.number_input("Approved Units (1st Semester)", 0, 20, 10)    
    grade_sem1 = st.number_input("Grade (1st Semester)", 0.0, 20.0, 10.0)

    st.subheader("Financial")

    tuition = st.selectbox(
        "Tuition Fees Up to Date",
        [0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes"
    )

    debtor = st.selectbox(
        "Debtor",
        [0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes"
    )

    scholarship = st.selectbox(
        "Scholarship Holder",
        [0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes"
    )

    submit = st.form_submit_button("Predict")

# Prediction
if submit:

    input_data = {
        'Gender': gender,
        'Marital_status': marital_status,  # FIX naming
        'Course': course,
        'Age_at_enrollment': age_at_enrollment,
        'Application_mode': application_mode,
        'Application_order': application_order,
        'Admission_grade': admission_grade,
        'Previous_qualification_grade': prev_grade,
        'Curricular_units_1st_sem_enrolled': enrolled_sem1,
        'Curricular_units_1st_sem_approved': approved_sem1,
        'Curricular_units_1st_sem_grade': grade_sem1,
        'Tuition_fees_up_to_date': tuition,
        'Debtor': debtor,
        'Scholarship_holder': scholarship
    }

    X = prepare_input(input_data, features)

    prob, pred = predict_dropout(X)

    st.divider()
    st.subheader("Prediction Result")

    st.metric("Dropout Probability", f"{prob:.2%}")

    if prob > 0.5:
        st.error("Medium-High Risk of Dropout")
    else:
        st.success("Low Risk")

    st.caption("Model: Logistic Regression | Threshold optimized via validation set")