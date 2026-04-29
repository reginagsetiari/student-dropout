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
st.markdown("Prediksi risiko dropout mahasiswa berdasarkan data semester 1")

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

yes_no = {0: "No", 1: "Yes"}

qualification_dict = {
    1: "Secondary education",
    2: "Higher education - bachelor's degree",
    3: "Higher education - degree",
    4: "Higher education - master's",
    5: "Higher education - doctorate",
    6: "Frequency of higher education",
    9: "12th year of schooling - not completed",
    10: "11th year of schooling - not completed",
    12: "Other - 11th year of schooling",
    14: "10th year of schooling",
    15: "10th year of schooling - not completed",
    19: "Basic education 3rd cycle (9th/10th/11th year) or equiv.",
    38: "Basic education 2nd cycle (6th/7th/8th year) or equiv.",
    39: "Technological specialization course",
    40: "Higher education - degree (1st cycle)",
    42: "Professional higher technical course",
    43: "Higher education - master (2nd cycle)"
}

parent_edu_dict = {
    1: "Secondary Education - 12th Year of Schooling or Eq.",
    2: "Higher Education - Bachelor's Degree",
    3: "Higher Education - Degree",
    4: "Higher Education - Master's",
    5: "Higher Education - Doctorate",
    6: "Frequency of Higher Education",
    9: "12th Year of Schooling - Not Completed",
    10: "11th Year of Schooling - Not Completed",
    11: "7th Year (Old)",
    12: "Other - 11th Year of Schooling",
    14: "10th Year of Schooling",
    18: "General commerce course",
    19: "Basic Education 3rd Cycle (9th/10th/11th Year) or Equiv.",
    22: "Technical-professional course",
    26: "7th year of schooling",
    27: "2nd cycle of the general high school course",
    29: "9th Year of Schooling - Not Completed",
    30: "8th year of schooling",
    34: "Unknown",
    35: "Can't read or write",
    36: "Can read without having a 4th year of schooling",
    37: "Basic education 1st cycle (4th/5th year) or equiv.",
    38: "Basic Education 2nd Cycle (6th/7th/8th Year) or Equiv.",
    39: "Technological specialization course",
    40: "Higher education - degree (1st cycle)",
    41: "Specialized higher studies course",
    42: "Professional higher technical course",
    43: "Higher Education - Master (2nd cycle)",
    44: "Higher Education - Doctorate (3rd cycle)"
}

parent_occ_dict = {
    0: "Student",
    1: "Representatives of the Legislative Power and Executive Bodies, Directors, Directors and Executive Managers",
    2: "Specialists in Intellectual and Scientific Activities",
    3: "Intermediate Level Technicians and Professions",
    4: "Administrative staff",
    5: "Personal Services, Security and Safety Workers and Sellers",
    6: "Farmers and Skilled Workers in Agriculture, Fisheries and Forestry",
    7: "Skilled Workers in Industry, Construction and Craftsmen",
    8: "Installation and Machine Operators and Assembly Workers",
    9: "Unskilled Workers",
    10: "Armed Forces Professions",
    90: "Other Situation",
    99: "(blank)",
    101: "Armed Forces Officers",
    102: "Armed Forces Sergeants",
    103: "Other Armed Forces personnel",
    112: "Directors of administrative and commercial services",
    114: "Hotel, catering, trade and other services directors",
    121: "Specialists in the physical sciences, mathematics, engineering and related techniques",
    122: "Health professionals",
    123: "Teachers",
    124: "Specialists in finance, accounting, administrative organization, public and commercial relations",
    131: "Intermediate level science and engineering technicians and professions",
    132: "Technicians and professionals, of intermediate level of health",
    134: "Intermediate level technicians from legal, social, sports, cultural and similar services",
    135: "Information and communication technology technicians",
    141: "Office workers, secretaries in general and data processing operators",
    143: "Data, accounting, statistical, financial services and registry-related operators",
    144: "Other administrative support staff",
    151: "Personal service workers",
    152: "Sellers",
    153: "Personal care workers and the like",
    154: "Protection and security services personnel",
    161: "Market-oriented farmers and skilled agricultural and animal production workers",
    163: "Farmers, livestock keepers, fishermen, hunters and gatherers, subsistence",
    171: "Skilled construction workers and the like, except electricians",
    172: "Skilled workers in metallurgy, metalworking and similar",
    174: "Skilled workers in electricity and electronics",
    175: "Workers in food processing, woodworking, clothing and other industries and crafts",
    181: "Fixed plant and machine operators",
    182: "Assembly workers",
    183: "Vehicle drivers and mobile equipment operators",
    192: "Unskilled workers in agriculture, animal production, fisheries and forestry",
    193: "Unskilled workers in extractive industry, construction, manufacturing and transport",
    194: "Meal preparation assistants",
    195: "Street vendors (except food) and street service providers"
}

# Input
with st.form("input_form"):

    st.subheader("Personal Information")
    c1, c2 = st.columns(2)
    with c1:
        gender = st.selectbox(
            "Gender",
            options=list(gender_dict.keys()),
            format_func=lambda x: gender_dict[x]
        )
    with c2:
        marital_status = st.selectbox(
            "Marital Status",
            options=list(marital_dict.keys()),
            format_func=lambda x: marital_dict[x]
        )
    st.divider()

    st.subheader("Academic Information")
    c3, c4, c5 = st.columns(3)
    with c3:
        course = st.selectbox(
            "Course",
            options=list(course_dict.keys()),
            format_func=lambda x: course_dict[x]
        )
        daytime = st.selectbox(
            "Daytime Attendance", [0, 1], 
            format_func=lambda x: "Evening" if x == 0 else "Daytime"
        )
        age_at_enrollment = st.number_input("Age at Enrollment", 17, 60, 20)
    with c4:
        application_mode = st.selectbox(
            "Application Mode",
            options=list(application_mode_dict.keys()),
            format_func=lambda x: application_mode_dict[x]
        )
        application_order = st.number_input("Application Order (0 = first choice)", 0, 9, 0)
        admission_grade = st.number_input("Admission Grade", 0.0, 200.0, 120.0)
    with c5:    
        prev_qualification = st.selectbox(
            "Previous Qualification",
            options=list(qualification_dict.keys()),
            format_func=lambda x: qualification_dict[x]
        )    
        prev_grade = st.number_input("Previous Qualification Grade", 0.0, 200.0, 120.0)
    st.divider()

    st.subheader("Academic Performance (1st Semester)")
    c6, c7 = st.columns(2)
    with c6:
        sem1_enrolled = st.number_input("1st Sem Enrolled", 0, 30, 6)
        sem1_evaluations = st.number_input("1st Sem Evaluations", 0, 30, 6)
        sem1_without_eval = st.number_input("1st Sem Without Evaluations", 0,30, 1)
    with c7:    
        sem1_approved = st.number_input("1st Sem Approved", 0, 30, 5)
        sem1_grade = st.number_input("1st Sem Grade", 0.0, 20.0, 10.0)
    st.divider()

    st.subheader("Financial")
    c8, c9, c10 = st.columns(3)
    with c8:
        tuition = st.selectbox(
            "Tuition Fees Up to Date", [0, 1],
            format_func=lambda x: yes_no[x]
        )
    with c9:
        debtor = st.selectbox(
            "Debtor", [0, 1],
            format_func=lambda x: yes_no[x]
        )
    with c10:
        scholarship = st.selectbox(
            "Scholarship Holder", [0, 1],
            format_func=lambda x: yes_no[x]
        )
    st.divider()

    st.subheader("Others Information")
    c11, c12, c13 = st.columns(3)
    with c11:
        displaced = st.selectbox(
            "Displaced", [0, 1],
            format_func=lambda x: yes_no[x]
        )
        international = st.selectbox(
            "International", [0, 1],
            format_func=lambda x: yes_no[x]
        )
        education_needs = st.selectbox(
            "Educational Special Needs", [0, 1],
            format_func=lambda x: yes_no[x]
        )
    with c12:
        mother_edu_label = st.selectbox(
            "Mother's Qualification", 
            options=list(parent_edu_dict.keys()), 
            format_func=lambda x: parent_edu_dict[x]
        )    
        mother_occ_label = st.selectbox(
            "Mother's Occupation", 
            options=list(parent_occ_dict.keys()), 
            format_func=lambda x: parent_occ_dict[x]
        )
    with c13:
        father_edu_label = st.selectbox(
            "Father's Qualification", 
            options=list(parent_edu_dict.keys()), 
            format_func=lambda x: parent_edu_dict[x]
        )
        father_occ_label = st.selectbox(
            "Father's Occupation", 
           options=list(parent_occ_dict.keys()), 
           format_func=lambda x: parent_occ_dict[x]
        )

    submit = st.form_submit_button("Predict")

# Prediction
if submit:

    input_data = {
        'Gender': gender,
        'Marital_status': marital_status, 
        'Course': course,
        'Daytime_evening_attendance' : daytime,
        'Age_at_enrollment': age_at_enrollment,
        'Application_mode': application_mode,
        'Application_order': application_order,
        'Admission_grade': admission_grade,
        'Previous_qualification' : prev_qualification,
        'Previous_qualification_grade': prev_grade,
        'Curricular_units_1st_sem_enrolled': sem1_enrolled,
        'Curricular_units_1st_sem_evaluations': sem1_evaluations,
        'Curricular_units_1st_sem_without_evaluations' : sem1_without_eval,
        'Curricular_units_1st_sem_approved': sem1_approved,
        'Curricular_units_1st_sem_grade': sem1_grade,
        'Tuition_fees_up_to_date': tuition,
        'Debtor': debtor,
        'Scholarship_holder': scholarship,
        'Displaced' : displaced,
        'International' : international,
        'Educational_special_needs' : education_needs,
        'Mothers_qualification' : mother_edu_label,
        'Mothers_occupation' : mother_occ_label,
        'Fathers_qualification': father_edu_label,
        'Fathers_occupation' : father_occ_label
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

    st.caption("Model: Logistic Regression | Trained on Semester 1 features only")