# Customer Churn Prediction using Artificial Neural Network (ANN)

## 📌 Project Overview

Customer Churn Prediction is a Machine Learning project that predicts whether a customer is likely to leave a bank or continue using its services.

This project uses an **Artificial Neural Network (ANN)** to analyze customer information and identify potential customer churn. A Streamlit web application is developed to provide an interactive interface where users can enter customer details and receive churn predictions.

## 🎯 Problem Statement

Customer churn is a major challenge for businesses, especially in the banking industry. Losing existing customers can negatively affect revenue, profitability, and business growth.

Banks need to identify customers who are likely to leave their services so that they can take preventive actions and improve customer retention.

The objective of this project is to develop an ANN-based predictive system that analyzes customer information and predicts whether a customer will churn or not.

## 🎯 Project Objectives

- Analyze customer data to identify churn patterns.
- Perform data preprocessing and feature engineering.
- Apply encoding techniques to categorical features.
- Scale numerical features using StandardScaler.
- Build and train an Artificial Neural Network.
- Predict customer churn using trained model.
- Deploy the model using Streamlit.

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Scikit-learn
- TensorFlow / Keras
- Streamlit
- Matplotlib
- Seaborn

## 📊 Dataset Features

The model uses the following customer attributes:

| Feature | Description |
|---|---|
| CreditScore | Customer credit score |
| Geography | Customer country |
| Gender | Customer gender |
| Age | Customer age |
| Tenure | Number of years with the bank |
| Balance | Customer account balance |
| NumOfProducts | Number of bank products |
| HasCrCard | Whether customer has a credit card |
| IsActiveMember | Whether customer is an active member |
| EstimatedSalary | Customer estimated salary |

**Target Variable:** Exited

- 0 – Customer will not churn.
- 1 – Customer will churn.

## ⚙️ Project Workflow

1. Data Collection
2. Exploratory Data Analysis (EDA)
3. Data Cleaning and Preprocessing
4. Categorical Feature Encoding
5. Feature Scaling using StandardScaler
6. Train-Test Split
7. ANN Model Building
8. Model Training and Evaluation
9. Model Serialization
10. Streamlit Application Development

## 🧠 Artificial Neural Network

An Artificial Neural Network is used to learn patterns from customer data and predict the probability of customer churn.

The ANN consists of:
- Input Layer
- Hidden Layers
- Output Layer

The output layer uses a sigmoid activation function to predict churn probability.

## 📈 Model Performance

| Evaluation Metric | Result |
|---|---:|
| Accuracy | **86.634%** |

The trained ANN model achieved an accuracy of **86.634%** on the evaluation dataset.

## 🌐 Streamlit Web Application

The project includes an interactive Streamlit application where users can:

- Enter customer information.
- Select customer geography and gender.
- View the customer feature values.
- Predict whether the customer is likely to churn.
- View the predicted churn probability.

## 📁 Project Structure

```text
ANN_Project/
│
├── app.py
├── model.h5
├── scaler.pkl
├── label_encoder.pkl
├── one_hot_encoder_geo.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

## ▶️ How to Run the Project

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project directory**

```bash
cd ANN_Project
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the environment (Windows)**

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the Streamlit application**

```bash
python -m streamlit run app.py
```

## 🔮 Future Improvements

- Improve model performance through hyperparameter tuning.
- Evaluate the model using precision, recall, F1-score, and ROC-AUC.
- Add customer churn risk categories.
- Improve the Streamlit dashboard with visual analytics.
- Experiment with different ANN architectures.

## 👨‍💻 Author

**Aditya Jamdar**

Computer Science Student | AI & ML Enthusiast

GitHub: [AdityaJamdar72](https://github.com/AdityaJamdar72)

---

⭐ If you find this project useful, consider giving it a star!