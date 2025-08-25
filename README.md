# 📘 Student Exam Score Prediction  

## 📌 Overview  
This project is part of my internship at **Elevvo Pathways**. The goal is to build a **Machine Learning model** that predicts student exam scores based on study habits, attendance, lifestyle, and motivation. It provides both **single prediction** and **batch prediction** through a **Streamlit UI**.  

## 📊 Dataset  
- **Size:** 6,607 records  
- **Features:** 19 (study-related, lifestyle, parental & school factors)  
- **Target:** `Exam_Score` (continuous value)  
- **Sample Features:**  
  - Hours_Studied  
  - Attendance  
  - Motivation_Level  
  - Previous_Scores  
  - Family_Income  
  - Teacher_Quality  
  - Extracurricular_Activities  
  - Gender, School_Type, etc.  

## ⚙️ Methodology  
1. **Data Preprocessing**  
   - Handled missing values with mode imputation  
   - Separated categorical & numerical features  
   - Encoded categorical features using OneHotEncoding  
   - Train-test split: 80-20  

2. **Modeling**  
   - **Linear Regression** (Best performing: R² ≈ 0.77, RMSE ≈ 1.8)  
   - Compared with Polynomial Regression (slightly lower performance)  

3. **Model Saving**  
   - Saved trained model using **joblib** for deployment  

4. **Deployment**  
   - Built **Streamlit UI** for:  
     ✅ Single Student Prediction (Form-based input)  
     ✅ Batch Prediction (CSV/XLSX upload)  
     ✅ Downloadable prediction results  

## 📈 Results  
- **Linear Regression Performance:**  
  - R² Score: **0.7696**  
  - RMSE: **1.8044**  
- **Polynomial Regression Performance:**  
  - R² Score: **0.7471**  
  - RMSE: **1.8906**  

## 💻 Usage  
1. Clone the repo:  
   ```bash
   git clone https://github.com/your-username/student-exam-score-prediction.git
   cd student-exam-score-prediction
   ```
2. Install requirements:  
   ```bash
   pip install -r requirements.txt
   ```
3. Run Streamlit app:  
   ```bash
   streamlit run app.py
   ```

## 📂 File Structure  
```
student-exam-score-prediction/
│── data/                  # Dataset files
│── model/                 # Saved model (.pkl)
│── demo_batch_students.csv # Sample batch file
│── app.py                 # Streamlit app
│── requirements.txt       # Dependencies
│── README.md              # Project documentation
```

## 🚀 Demo  
- Single input: Predict exam score by filling student details.  
- Batch prediction: Upload a CSV/Excel file with student data.  

## 🙌 Acknowledgment  
This project was completed during my **ML Internship at Elevvo Pathways**.  
