# CUSTOMER_CHURN_PREDICTION_FOR_BANKS_IN_VARIOUS_PLACES
An End-to-End Customer Churn Prediction application built using an Artificial Neural Network (ANN) and TensorFlow. Features an interactive web-based interface built with Streamlit to predict the likelihood of bank customer exits based on demographic and financial profiles.

# 🏦 Bank Customer Churn Prediction

An end-to-end machine learning project that predicts bank customer churn using an **Artificial Neural Network (ANN)** built with TensorFlow and Keras, deployed through Streamlit.

🚀 **[View Live Application](https://customerchurnpredictionforbanksinvariousplaces-h48krn3okzms9o2.streamlit.app/)**

---

## 📌 Overview

Customer churn is one of the major challenges faced by banking institutions. Identifying customers who are likely to leave helps businesses understand customer behavior and improve customer retention strategies.

This project uses an Artificial Neural Network to predict the likelihood of a bank customer leaving based on demographic and financial information.

The trained model is integrated into an interactive Streamlit application where users can enter customer details and obtain predictions.

## 🎯 Objectives

- Build a deep learning model for bank customer churn prediction.
- Implement an Artificial Neural Network using TensorFlow and Keras.
- Perform data preprocessing and feature transformation.
- Develop an interactive prediction interface using Streamlit.
- Deploy the machine learning application for public access.

## ✨ Features

- Interactive web-based prediction interface.
- ANN-based customer churn classification.
- Customer demographic and financial data inputs.
- Categorical encoding and feature scaling.
- Integration of a trained deep learning model.
- Public deployment using Streamlit Community Cloud.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| TensorFlow & Keras | Deep learning and ANN |
| Pandas | Data manipulation |
| NumPy | Numerical computations |
| Scikit-learn | Data preprocessing |
| Streamlit | Web application |
| Pickle | Saving preprocessing objects |
| Git & GitHub | Version control |

## 📊 Input Features

The application accepts the following customer attributes:

- Credit Score
- Geography
- Gender
- Age
- Tenure
- Account Balance
- Number of Products
- Credit Card Ownership
- Active Membership Status
- Estimated Salary

## 🧠 Model Workflow

The prediction pipeline follows these steps:

1. Collect customer information through the Streamlit interface.
2. Encode categorical variables using saved encoders.
3. Transform numerical features using a saved scaler.
4. Pass the preprocessed input to the trained ANN model.
5. Generate the customer churn prediction.

## 📁 Project Structure

```text
CUSTOMER_CHURN_PREDICTION_FOR_BANKS_IN_VARIOUS_PLACES/
│
├── app.py
├── model.h5
├── label_encode_gender.pkl
├── ohe.pkl
├── scalar.pkl
├── Churn_Modelling.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/chittela-madhu-snehith-reddy/CUSTOMER_CHURN_PREDICTION_FOR_BANKS_IN_VARIOUS_PLACES.git
```

### 2. Navigate to the project directory

```bash
cd CUSTOMER_CHURN_PREDICTION_FOR_BANKS_IN_VARIOUS_PLACES
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 🌐 Live Deployment

The application is deployed using **Streamlit Community Cloud**.

**[🚀 Open Bank Customer Churn Prediction Application](https://customerchurnpredictionforbanksinvariousplaces-h48krn3okzms9o2.streamlit.app/)**


## 👨‍💻 Author

**Chittela Madhu Snehith Reddy**

- GitHub: [chittela-madhu-snehith-reddy](https://github.com/chittela-madhu-snehith-reddy)

---

⭐ If you find this project useful or interesting, consider giving the repository a star.

*This project is developed for educational and demonstration purposes. Predictions should not be treated as definitive business or financial decisions.*
