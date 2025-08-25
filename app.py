import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("student_score_model.pkl")

st.title("🎓 Student Exam Score Prediction")

st.sidebar.header("Choose Mode")
option = st.sidebar.radio("Select Prediction Type:", ["Single Prediction", "Batch Prediction"])

# Single Prediction
if option == "Single Prediction":
    st.header("📌 Enter Student Details")

    # Numerical inputs
    Hours_Studied = st.number_input("Hours Studied", min_value=0, max_value=50, value=20)
    Attendance = st.number_input("Attendance (%)", min_value=0, max_value=100, value=80)
    Sleep_Hours = st.number_input("Sleep Hours", min_value=0, max_value=12, value=7)
    Previous_Scores = st.number_input("Previous Scores", min_value=0, max_value=100, value=75)
    Tutoring_Sessions = st.number_input("Tutoring Sessions", min_value=0, max_value=10, value=1)
    Physical_Activity = st.number_input("Physical Activity (hours/week)", min_value=0, max_value=10, value=3)

    # Categorical inputs
    Parental_Involvement = st.selectbox("Parental Involvement", ["Low", "Medium", "High"])
    Access_to_Resources = st.selectbox("Access to Resources", ["Low", "Medium", "High"])
    Extracurricular_Activities = st.selectbox("Extracurricular Activities", ["Yes", "No"])
    Motivation_Level = st.selectbox("Motivation Level", ["Low", "Medium", "High"])
    Internet_Access = st.selectbox("Internet Access", ["Yes", "No"])
    Family_Income = st.selectbox("Family Income", ["Low", "Medium", "High"])
    Teacher_Quality = st.selectbox("Teacher Quality", ["Low", "Medium", "High"])
    School_Type = st.selectbox("School Type", ["Public", "Private"])
    Peer_Influence = st.selectbox("Peer Influence", ["Positive", "Negative", "Neutral"])
    Learning_Disabilities = st.selectbox("Learning Disabilities", ["Yes", "No"])
    Parental_Education_Level = st.selectbox("Parental Education Level", ["High School", "College", "Postgraduate"])
    Distance_from_Home = st.selectbox("Distance from Home", ["Near", "Moderate", "Far"])
    Gender = st.selectbox("Gender", ["Male", "Female"])

    # Collect inputs into DataFrame
    input_data = pd.DataFrame([[
        Hours_Studied, Attendance, Parental_Involvement, Access_to_Resources, Extracurricular_Activities,
        Sleep_Hours, Previous_Scores, Motivation_Level, Internet_Access, Tutoring_Sessions,
        Family_Income, Teacher_Quality, School_Type, Peer_Influence, Physical_Activity,
        Learning_Disabilities, Parental_Education_Level, Distance_from_Home, Gender
    ]], columns=[
        'Hours_Studied', 'Attendance', 'Parental_Involvement', 'Access_to_Resources', 'Extracurricular_Activities',
        'Sleep_Hours', 'Previous_Scores', 'Motivation_Level', 'Internet_Access', 'Tutoring_Sessions',
        'Family_Income', 'Teacher_Quality', 'School_Type', 'Peer_Influence', 'Physical_Activity',
        'Learning_Disabilities', 'Parental_Education_Level', 'Distance_from_Home', 'Gender'
    ])

    if st.button("Predict Score"):
        prediction = model.predict(input_data)[0]
        st.success(f"✅ Predicted Exam Score: {prediction:.2f}")

# Batch Prediction
elif option == "Batch Prediction":
    st.header("📂 Upload CSV/XLSX File for Batch Prediction")

    uploaded_file = st.file_uploader("Upload your file", type=["csv", "xlsx"])

    if uploaded_file is not None:
        if uploaded_file.name.endswith(".csv"):
            data = pd.read_csv(uploaded_file)
        else:
            data = pd.read_excel(uploaded_file)

        st.write("📊 Uploaded Data Preview:", data.head())

        try:
            predictions = model.predict(data)
            data["Predicted_Exam_Score"] = predictions
            st.write("✅ Predictions:", data.head())

            # Download option
            csv = data.to_csv(index=False).encode('utf-8')
            st.download_button("Download Predictions", data=csv, file_name="predicted_scores.csv", mime="text/csv")

        except Exception as e:
            st.error(f"Error: {e}")
