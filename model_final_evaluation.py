
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import make_pipeline

from sklearn.naive_bayes import (
    MultinomialNB,
    ComplementNB
)

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. Load dataset
print("Loading dataset...")

df = pd.read_csv("data/processed/sms_cleaned.csv")

X = df["message"].fillna("").astype(str)
y = df["label"].str.lower().str.strip()

# 2. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 3. Define models
models = {
    "Multinomial Naive Bayes": MultinomialNB(),
    "Complement Naive Bayes": ComplementNB()
}

# 4. Evaluate both models
for name, classifier in models.items():

    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)

    pipeline = make_pipeline(
        TfidfVectorizer(max_features=3000),
        classifier
    )

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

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

    print("Confusion Matrix:")
    print(confusion_matrix(
        y_test,
        predictions,
        labels=["ham", "spam"]
    ))

print("\nFinal evaluation completed!")
