# Student Placement Predictor 🎓

## 🌐 Live Demo

**Try the application here:** https://student-placement-predictor-btechstudent.streamlit.app/
A Machine Learning-based web application that predicts the placement status of engineering students based on their academic performance, skills, internships, projects, and other relevant factors.

The project uses classification algorithms to analyse student profiles and estimate their likelihood of being placed.

## 📌 Project Overview

Getting placed is an important milestone for engineering students. Academic performance, technical skills, internships, projects, and extracurricular activities can all contribute to placement outcomes.

This project aims to build a machine learning model that predicts whether a student is likely to be placed based on these factors.

The final model is integrated into a Streamlit web application, allowing users to enter their details and receive a placement prediction.

## 🎯 Objectives

- Analyse factors influencing student placement outcomes.
- Perform Exploratory Data Analysis (EDA).
- Train and evaluate multiple classification algorithms.
- Compare model performance using appropriate evaluation metrics.
- Select and tune the best-performing model.
- Develop an interactive web application for placement prediction.

## 📊 Dataset

The project uses the Campus Recruitment dataset available on Hugging Face:

**Dataset:** [Krooz/Campus_Recruitment_CSV](https://huggingface.co/datasets/Krooz/Campus_Recruitment_CSV)

The dataset contains student-related attributes and their corresponding placement status.

### Features Used

| Feature                   | Description                                     |
| ------------------------- | ----------------------------------------------- |
| CGPA                      | Student's cumulative grade point average        |
| Internships               | Number of internships completed                 |
| Projects                  | Number of projects completed                    |
| Workshops/Certifications  | Number of workshops or certifications           |
| AptitudeTestScore         | Aptitude test score                             |
| SoftSkillsRating          | Rating of student's soft skills                 |
| ExtracurricularActivities | Participation in extracurricular activities     |
| PlacementTraining         | Whether the student attended placement training |
| SSC_Marks                 | Secondary school marks                          |
| HSC_Marks                 | Higher secondary school marks                   |

**Target Variable:** `PlacementStatus`

- 0 – Not Placed
- 1 – Placed

## ⚙️ Technologies Used

- **Programming Language:** Python
- **Data Manipulation:** Pandas, NumPy
- **Data Visualisation:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Model Persistence:** Joblib
- **Web Application:** Streamlit
- **Development Environment:** Google Colab, VS Code
- **Version Control:** Git and GitHub

## 🧠 Machine Learning Workflow

1. Dataset collection and loading.
2. Exploratory Data Analysis.
3. Data preprocessing and categorical encoding.
4. Train-test splitting.
5. Feature scaling.
6. Model training and evaluation.
7. Stratified 5-Fold Cross-Validation.
8. Hyperparameter tuning using GridSearchCV.
9. Final model selection.
10. Integration with Streamlit.

## 🤖 Models Implemented

The following classification algorithms were explored:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier
4. K-Nearest Neighbors (KNN)
5. Support Vector Machine (SVM)

### Model Comparison

The following are the mean cross-validation results obtained during model evaluation.

| Model               | Accuracy | F1-Score | ROC-AUC |
| ------------------- | -------: | -------: | ------: |
| Logistic Regression |   80.19% |    0.765 |   0.881 |
| Decision Tree       |   71.68% |    0.667 |   0.711 |
| Random Forest       |   78.48% |    0.726 |   0.850 |
| KNN                 |   77.49% |    0.729 |   0.833 |
| SVM                 |   80.07% |    0.758 |   0.854 |

### Final Model

Logistic Regression was selected as the preferred model based on its overall performance.

Hyperparameter tuning was performed using GridSearchCV.

**Best Parameters:**

- C: 0.1
- Solver: lbfgs

**Best Cross-Validation ROC-AUC:** 0.8806

### Final Test Results

| Metric             |  Score |
| ------------------ | -----: |
| Accuracy           | 79.58% |
| Precision (Placed) |   0.74 |
| Recall (Placed)    |   0.78 |
| F1-Score (Placed)  |   0.76 |

The final model is evaluated on a held-out test set that was not used during hyperparameter tuning.

## 📁 Project Structure

```text
Student-Placement-Predictor/
│
├── dataset/
│   └── placement_data.csv
│
├── notebooks/
│   └── EDA_and_Training.ipynb
│
├── models/
│   └── placement_model.pkl
│
├── app.py
│
├── requirements.txt
│
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Student-Placement-Predictor.git
```

### 2. Navigate to the project directory

```bash
cd Student-Placement-Predictor
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

## 💻 Application Features

- Interactive student information form.
- Placement status prediction.
- Estimated placement probability.
- Simple and user-friendly interface.

## 🔮 Future Improvements

- Experiment with additional machine learning algorithms.
- Improve model performance through feature engineering and hyperparameter optimisation.
- Evaluate probability calibration.
- Incorporate more representative and diverse student placement datasets.
- Add visual insights into factors influencing placement predictions.
- Deploy the application online.

## ⚠️ Disclaimer

This project is developed for educational and learning purposes.

Predictions are based on patterns in the selected dataset and should not be treated as guaranteed placement outcomes or definitive assessments of a student's abilities.

The dataset's representativeness of real-world engineering placements has not been independently established.

## 👩‍💻 Author

**Shreya Arya**

B.Tech – Computer Science and Engineering

Interested in Machine Learning, Data Science, and Software Development.

---

⭐ If you find this project interesting, feel free to explore the repository!
