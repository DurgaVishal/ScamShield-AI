
import pandas as pd

from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import make_pipeline

from sklearn.naive_bayes import (
    MultinomialNB,
    ComplementNB
)

from sklearn.metrics import make_scorer
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score
)


# ==========================================
# 1. LOAD DATASET
# ==========================================

print("Loading dataset...")

df = pd.read_csv("data/processed/sms_cleaned.csv")

X = df["message"].fillna("").astype(str)

y = df["label"].str.lower().str.strip()

print("\nTotal messages:", len(df))

print("\nLabel distribution:")
print(y.value_counts())


# ==========================================
# 2. CROSS VALIDATION
# ==========================================

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)


# ==========================================
# 3. EVALUATION METRICS
# ==========================================

scoring = {
    "accuracy": "accuracy",

    "precision": make_scorer(
        precision_score,
        pos_label="spam",
        zero_division=0
    ),

    "recall": make_scorer(
        recall_score,
        pos_label="spam",
        zero_division=0
    ),

    "f1": make_scorer(
        f1_score,
        pos_label="spam",
        zero_division=0
    )
}


# ==========================================
# 4. DEFINE MODELS
# ==========================================

models = {
    "Multinomial Naive Bayes": MultinomialNB(),

    "Complement Naive Bayes": ComplementNB()
}


# ==========================================
# 5. MODEL COMPARISON
# ==========================================

results = []

for name, classifier in models.items():

    print("\n" + "=" * 45)
    print("Evaluating:", name)
    print("=" * 45)

    pipeline = make_pipeline(
        TfidfVectorizer(max_features=3000),
        classifier
    )

    scores = cross_validate(
        pipeline,
        X,
        y,
        cv=cv,
        scoring=scoring,
        return_train_score=False,
        n_jobs=-1
    )

    result = {
        "Model": name,
        "Accuracy": scores["test_accuracy"].mean(),
        "Precision": scores["test_precision"].mean(),
        "Recall": scores["test_recall"].mean(),
        "F1 Score": scores["test_f1"].mean()
    }

    results.append(result)

    print(f"Accuracy:  {result['Accuracy'] * 100:.2f}%")
    print(f"Precision: {result['Precision'] * 100:.2f}%")
    print(f"Recall:    {result['Recall'] * 100:.2f}%")
    print(f"F1 Score:  {result['F1 Score'] * 100:.2f}%")


# ==========================================
# 6. DISPLAY RESULTS
# ==========================================

comparison = pd.DataFrame(results)

print("\n\nMODEL COMPARISON RESULTS")

print(
    comparison.to_string(
        index=False,
        formatters={
            "Accuracy": "{:.4f}".format,
            "Precision": "{:.4f}".format,
            "Recall": "{:.4f}".format,
            "F1 Score": "{:.4f}".format
        }
    )
)


# ==========================================
# 7. SELECT BEST MODEL
# ==========================================

best_model = comparison.loc[
    comparison["F1 Score"].idxmax()
]

print("\nBest model based on spam F1-score:")

print(best_model["Model"])

print(
    f"Spam F1 Score: "
    f"{best_model['F1 Score'] * 100:.2f}%"
)

print("\nModel comparison completed!")
