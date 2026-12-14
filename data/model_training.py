
import pandas as pd
import pickle
import os

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import ComplementNB

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. LOAD DATASET
print("Loading dataset...")

df = pd.read_csv("data/processed/sms_cleaned.csv")

X = df["message"].fillna("").astype(str)
y = df["label"].str.lower().str.strip()

print("Total messages:", len(df))
print("\nLabel distribution:")
print(y.value_counts())

# 2. SPLIT DATASET
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 3. TF-IDF FEATURE EXTRACTION
print("\nExtracting TF-IDF features...")

vectorizer = TfidfVectorizer(max_features=3000)

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# 4. TRAIN COMPLEMENT NAIVE BAYES
print("\nTraining Complement Naive Bayes...")

model = ComplementNB()
model.fit(X_train_tfidf, y_train)

# 5. MODEL EVALUATION
predictions = model.predict(X_test_tfidf)

print("\nMODEL EVALUATION RESULTS")

print("\nAccuracy:")
print(f"{accuracy_score(y_test, predictions) * 100:.2f}%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions,
        labels=["ham", "spam"],
        target_names=["Ham", "Spam"],
        zero_division=0
    )
)

print("\nConfusion Matrix:")
print(
    confusion_matrix(
        y_test,
        predictions,
        labels=["ham", "spam"]
    )
)

# 6. SAVE MODEL AND VECTORIZER
os.makedirs("models", exist_ok=True)

with open("models/spam_model.pkl", "wb") as file:
    pickle.dump(model, file)

with open("models/tfidf_vectorizer.pkl", "wb") as file:
    pickle.dump(vectorizer, file)

print("\nComplement Naive Bayes model saved successfully!")
print("TF-IDF vectorizer saved successfully!")
