import streamlit as st

st.title("Career Drift Predictor")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

cgpa = st.number_input("Enter CGPA", 0.0, 10.0)

python_skill = st.selectbox("Python Skill", ["Yes", "No"])
sql_skill = st.selectbox("SQL Skill", ["Yes", "No"])
ml_skill = st.selectbox("Machine Learning Skill", ["Yes", "No"])
web_skill = st.selectbox("Web Development Skill", ["Yes", "No"])
communication_skill = st.selectbox(
    "Communication Skill",
    ["Good", "Average", "Poor"]
)

if st.button("Predict Career"):

    skills = []

    if python_skill == "Yes":
        skills.append("Python")

    if sql_skill == "Yes":
        skills.append("SQL")

    if ml_skill == "Yes":
        skills.append("Machine Learning")

    if web_skill == "Yes":
        skills.append("Web Development")

    st.write("Detected Skills:", skills)

    required_skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Web Development"
    ]

    missing_skills = []

    for skill in required_skills:
        if skill not in skills:
            missing_skills.append(skill)

    st.write("Missing Skills:", missing_skills)

    score = 50

    if python_skill == "Yes":
        score += 10

    if sql_skill == "Yes":
        score += 10

    if ml_skill == "Yes":
        score += 10

    if web_skill == "Yes":
        score += 10

    if communication_skill == "Good":
        score += 10

    st.write("Career Readiness Score:", score, "%")

    if cgpa >= 8 and python_skill == "Yes" and ml_skill == "Yes":
        st.success("Predicted Career: Data Scientist")

    elif cgpa >= 7 and python_skill == "Yes" and web_skill == "Yes":
        st.success("Predicted Career: Software Developer")

    elif communication_skill == "Good" and sql_skill == "Yes":
        st.success("Predicted Career: Business Analyst")

    else:
        st.success("Predicted Career: Support Engineer")

    if len(missing_skills) > 0:
        st.subheader("Learning Roadmap")

        for skill in missing_skills:
            st.write("Learn:", skill)