# 🛡️ ScamShield-AI

A machine learning-based SMS spam detection application that analyzes text messages and classifies them as **Spam** or **Normal (Ham)**. It combines Natural Language Processing (NLP), machine learning, and rule-based risk detection to identify potentially suspicious messages.

## 📌 About the Project

ScamShield-AI is a Python-based machine learning project designed to detect unwanted and potentially suspicious SMS messages.

Users can enter a message through an interactive Streamlit web application and receive:
- Machine learning classification (Spam or Ham).
- Risk assessment (Low, Medium, or High).
- Detected suspicious indicators.
- Prediction confidence and probability information.

## 🎯 Objectives

- Detect spam SMS messages using machine learning.
- Process and clean raw text data.
- Convert text into numerical features using TF-IDF.
- Train and compare machine learning classification models.
- Identify suspicious message patterns using rule-based detection.
- Combine machine learning predictions with risk indicators.
- Develop an interactive web application for message analysis.

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorization
- Complement Naive Bayes
- Multinomial Naive Bayes
- Regular Expressions (Regex)
- Streamlit
- Pickle
- Matplotlib and Seaborn (for data visualization)

## 🔄 Machine Learning Workflow

1. Dataset collection using the SMS Spam Collection dataset.
2. Data exploration and analysis.
3. Text preprocessing and cleaning.
4. Duplicate removal.
5. Feature extraction using TF-IDF.
6. Splitting data into training and testing sets.
7. Training machine learning models.
8. Comparing Multinomial Naive Bayes and Complement Naive Bayes.
9. Evaluating model performance.
10. Saving the trained model and TF-IDF vectorizer.
11. Detecting suspicious patterns using rule-based indicators.
12. Deploying the application using Streamlit.

## 🤖 Model Comparison

Two machine learning algorithms were evaluated:

| Model | Accuracy | Spam Precision | Spam Recall | Spam F1-score |
|---|---:|---:|---:|---:|
| Multinomial Naive Bayes | 97.25% | 99.80% | 78.41% | 87.82% |
| Complement Naive Bayes | 97.35% | 86.69% | 93.41% | 89.91% |

*These figures are from the five-fold cross-validation comparison.*

**Selected Model:** Complement Naive Bayes, based on its higher spam recall and F1-score in the comparison.

## 📊 Final Model Evaluation

The selected Complement Naive Bayes model was evaluated using an 80:20 train-test split.

- **Dataset:** SMS Spam Collection
- **Total messages:** 5,169
- **Training data:** 80%
- **Testing data:** 20%
- **Feature extraction:** TF-IDF
- **Algorithm:** Complement Naive Bayes
- **Test accuracy:** 97.10%

### Spam Classification Metrics

| Metric | Result |
|---|---:|
| Precision | 84% |
| Recall | 95% |
| F1-score | 89% |

## 🚀 Features

- SMS message input.
- Spam and normal message classification.
- Risk assessment: Low, Medium, and High.
- Rule-based suspicious indicator detection.
- Detection of suspicious links.
- Urgency and threat pattern detection.
- OTP and credential request detection.
- Fake reward and financial fraud indicators.
- Prediction probability information.
- Interactive dark-themed Streamlit interface.

## 📁 Project Structure

```text
ScamShield-AI/
│
├── data/
│   ├── processed/
│   │   └── sms_cleaned.csv
│   ├── raw/
│   │   └── SMSSpamCollection.txt
│   ├── data_exploration.py
│   ├── eda.py
│   ├── feature_extraction.py
│   ├── model_training.py
│   └── text_preprocessing.py
│
├── models/
│   ├── spam_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── app.py
├── predict.py
├── risk_indicators.py
├── model_comparison.py
├── model_final_evaluation.py
├── README.md
├── requirements.txt
└── objectives.md
```

## 💻 Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/DurgaVishal/ScamShield-AI.git
```

### 2. Navigate to the project folder

```bash
cd ScamShield-AI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

### 5. Open in your browser

```text
http://localhost:8501
```

## 🧪 Model Training

To retrain the Complement Naive Bayes model, run:

```bash
python data/model_training.py
```

The trained model and TF-IDF vectorizer are saved in the `models/` directory.

## ⚠️ Disclaimer

ScamShield-AI is an educational machine learning project. It uses an SMS spam classification dataset and rule-based indicators. It is not a comprehensive or guaranteed fraud detection system.

Its predictions may contain false positives and false negatives. Always verify suspicious messages independently and never share sensitive information such as passwords, PINs, or OTPs.

## 🔮 Future Improvements

- Evaluate using dedicated phishing and scam message datasets.
- Improve detection of new and evolving scam patterns.
- Explore additional machine learning algorithms.
- Improve false-positive detection.
- Expand the application to support more message formats.

## 👩‍💻 Author

Developed as a personal machine learning project to explore Natural Language Processing, text classification, model evaluation, rule-based detection, and machine learning deployment using Streamlit.
