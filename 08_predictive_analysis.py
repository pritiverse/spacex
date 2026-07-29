"""
STAGE 8 — Predictive Analysis
Rubric: 1.15 (Predictive Analysis slide: multiple models, evaluation,
confusion matrix, best model explanation, conclusion with insights)

Trains 4 classifiers to predict Falcon 9 first-stage landing success,
compares them with cross-validated accuracy, and plots the confusion
matrix for the best one.
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, accuracy_score, classification_report

os.makedirs("images", exist_ok=True)

df = pd.read_csv("data/spacex_clean.csv")
X = pd.read_csv("data/spacex_features.csv")
y = df["Class"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

models = {
    "Logistic Regression": (LogisticRegression(max_iter=1000), {"C": [0.01, 0.1, 1, 10]}),
    "Support Vector Machine": (SVC(), {"C": [0.1, 1, 10], "kernel": ["linear", "rbf"]}),
    "Decision Tree": (DecisionTreeClassifier(random_state=42), {"max_depth": [2, 4, 6, None]}),
    "K-Nearest Neighbors": (KNeighborsClassifier(), {"n_neighbors": [3, 5, 7, 9]}),
}

results = {}
best_estimators = {}

for name, (model, params) in models.items():
    grid = GridSearchCV(model, params, cv=5, scoring="accuracy")
    grid.fit(X_train_scaled, y_train)
    preds = grid.predict(X_test_scaled)
    acc = accuracy_score(y_test, preds)
    results[name] = acc
    best_estimators[name] = grid.best_estimator_
    print(f"{name}: best_params={grid.best_params_}, test_accuracy={acc:.3f}")

# --- Compare models ---
results_df = pd.Series(results).sort_values(ascending=False)
print("\nModel comparison (test accuracy):")
print(results_df)

plt.figure(figsize=(8, 5))
results_df.plot(kind="bar", color="#3b6fd6")
plt.title("Model Comparison — Test Accuracy")
plt.ylabel("Accuracy")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig("images/model_comparison.png", dpi=150)
plt.close()

# --- Best model: confusion matrix ---
best_name = results_df.index[0]
best_model = best_estimators[best_name]
preds = best_model.predict(X_test_scaled)

cm = confusion_matrix(y_test, preds)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["No Landing", "Landing Success"])
disp.plot(cmap="Blues")
plt.title(f"Confusion Matrix — Best Model: {best_name}")
plt.tight_layout()
plt.savefig("images/confusion_matrix.png", dpi=150)
plt.close()

print(f"\nBest model: {best_name} (test accuracy {results_df.iloc[0]:.3f})")
print("\nClassification report:")
print(classification_report(y_test, preds, target_names=["No Landing", "Landing Success"]))

print("\nSaved images/model_comparison.png and images/confusion_matrix.png")
print("Use these + the printed metrics for slide 1.15 (best-model explanation + conclusion).")
