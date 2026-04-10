# 🚗 Car Price Prediction App

A Machine Learning project that predicts car prices based on various features using **Scikit-learn**, deployed with a **Streamlit web app** and automated using **CI/CD pipelines**.

---

## 📌 Project Overview

This project builds a regression model to estimate car prices. It includes:

* Data preprocessing
* Model training using Scikit-learn
* Model serialization
* Interactive UI using Streamlit

---

## 🚀 CI/CD Pipeline

This project implements a complete CI/CD workflow:

### ✅ Continuous Integration

* Code pushed to GitHub
* Pipeline automatically:

  * Installs dependencies
  * Converts `.ipynb` → `.py`
  * Runs application tests

### ✅ Continuous Deployment

* Integrated with:

  * GitHub Actions (for automation)
  * Jenkins (for advanced pipeline setup)
* Ready for deployment on AWS EC2

---



## ▶️ How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/your-username/car-price-predictor.git
cd car-price-predictor
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

---

## 📊 Model Details

* Algorithm: Regression Model (Scikit-learn Pipeline)
* Input: Car features
* Output: Predicted price

---

## ⚠️ Notes

* Ensure correct version of Scikit-learn for model compatibility
* Do not run Streamlit UI inside CI pipeline

---

## 🤝 Contributing

Feel free to fork and contribute!

---

