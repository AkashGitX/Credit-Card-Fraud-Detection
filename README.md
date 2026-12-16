# 💳 Credit Card Fraud Detection

A Machine Learning project that detects fraudulent credit card transactions using classification techniques. The project focuses on identifying suspicious transactions, handling imbalanced datasets using **SMOTE (Synthetic Minority Over-sampling Technique)**, and evaluating model performance using the **ROC-AUC score**.

## 📌 Project Overview

Credit card fraud is a major challenge in digital financial transactions. Fraudulent activities can cause significant financial losses for both customers and financial institutions.

This project uses machine learning techniques to classify credit card transactions as legitimate or fraudulent. It applies data preprocessing, class imbalance handling, model evaluation, and data visualization to improve fraud detection performance.

## 🎯 Objectives

- Develop a machine learning classification model to detect fraudulent transactions.
- Analyze transaction data to identify patterns and trends.
- Handle class imbalance using SMOTE.
- Evaluate model performance using the ROC-AUC score.
- Visualize feature importance and data distributions to understand the dataset and model behavior.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Scikit-learn | Machine learning model development and evaluation |
| Pandas | Data manipulation and preprocessing |
| Matplotlib | Data visualization |
| SMOTE | Handling imbalanced datasets |
| Jupyter Notebook | Experimentation and model development |

## ⚙️ Project Workflow

### 1. Data Loading and Preprocessing
- Loaded transaction datasets using Pandas.
- Explored the dataset to understand its structure and feature distributions.
- Prepared the data for machine learning classification.

### 2. Handling Class Imbalance
Credit card fraud datasets generally contain significantly fewer fraudulent transactions than legitimate ones.

To address this challenge, **SMOTE** was applied to generate synthetic samples for the minority class, helping the model learn fraudulent transaction patterns more effectively.

### 3. Model Development
- Developed a classification model using Scikit-learn.
- Trained the model using the prepared transaction data.
- Used the trained model to identify potentially fraudulent transactions.

### 4. Model Evaluation
Evaluated the classification model using the **ROC-AUC score** to measure its ability to distinguish between fraudulent and legitimate transactions.

### 5. Data Visualization
Used Matplotlib to visualize:
- Feature importance.
- Data distributions.
- Patterns in transaction data.

These visualizations helped in understanding the dataset and refining model performance.

## 📂 Project Structure

```text
Credit-Card-Fraud-Detection/
│
└── Atm_Fraud_Detection-main/
    │
    ├── .ipynb_checkpoints/
    │
    ├── Credit_card_fraud_detection.ipynb
    ├── Credit_card_fraud_detection copy.ipynb
    ├── new_test.ipynb
    ├── test.ipynb
    │
    ├── balanced_dataset.csv
    ├── fraud.py
    ├── ml.py
    ├── model.pkl
    ├── heart.csv
    │
    └── .gitattributes
```

## 🚀 Getting Started

Follow these steps to run the project locally.

### Prerequisites

Make sure you have the following installed:

- Python 3.x
- pip
- Jupyter Notebook
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/AkashGitX/Credit-Card-Fraud-Detection.git
```

### 2. Navigate to the Project Directory

```bash
cd Credit-Card-Fraud-Detection/Atm_Fraud_Detection-main
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install pandas numpy scikit-learn matplotlib imbalanced-learn jupyter
```

### 5. Run the Project

To open the Jupyter Notebook:

```bash
jupyter notebook
```

Open the relevant `Credit_card_fraud_detection.ipynb` notebook and execute the cells sequentially.

You can also explore the Python implementation through `fraud.py` and `ml.py`.

## 📊 Model Evaluation

The project uses the following evaluation approach:

**ROC-AUC Score**

ROC-AUC (Receiver Operating Characteristic – Area Under the Curve) measures how effectively a classification model distinguishes between different classes.

It is particularly useful for evaluating fraud detection systems where the dataset contains imbalanced classes.

## 🔑 Key Features

- Machine learning-based fraud detection.
- Classification of fraudulent and legitimate transactions.
- SMOTE-based class imbalance handling.
- ROC-AUC-based model evaluation.
- Feature importance visualization.
- Transaction data analysis and visualization.
- Saved trained model for potential reuse.

## 🔮 Future Improvements

- Experiment with advanced classification algorithms such as Random Forest, XGBoost, and Gradient Boosting.
- Improve fraud detection using hyperparameter tuning.
- Deploy the trained model through a REST API using Flask or FastAPI.
- Develop an interactive dashboard for real-time fraud monitoring.
- Integrate real-time transaction prediction capabilities.

## 👨‍💻 Author

**Akash Sutradhar**

- GitHub: [@AkashGitX](https://github.com/AkashGitX)
- LinkedIn: [Akash Sutradhar](https://www.linkedin.com/in/akash-sutradhar-b6a305287/)

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub!

---

**Built with Python, Scikit-learn, Pandas, and Matplotlib.**
