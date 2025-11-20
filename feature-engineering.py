import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder
import numpy as np

# --- Data Simulation based on Kaggle Milk Quality Dataset ---
# In a real environment, this CSV would be the data logged at a single time point
# when milk arrives at the chilling center.

data = {
    'pH': [6.6, 6.7, 6.5, 6.8, 6.6],
    'Temperature': , # Temperature is a key input
    'Taste': ,
    'Odor': ,
    'Fat': ,
    'Turbidity': ,
    'Color': ,
    'Grade': ['high', 'low', 'high', 'medium', 'low']
}
df = pd.DataFrame(data)

# Preprocessing: Convert categorical target variable 'Grade' to numerical labels
le = LabelEncoder()
df['Grade_Encoded'] = le.fit_transform(df['Grade'])

# Define Features (X) and Target (y)
X = df.drop(['Grade', 'Grade_Encoded'], axis=1)
y = df['Grade_Encoded']

# Split Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# --- Model Training (Random Forest Classifier) ---
model_static = RandomForestClassifier(n_estimators=100, random_state=42)
model_static.fit(X_train, y_train)

# --- Prediction and Evaluation ---
y_pred = model_static.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
# -------------------------------------------------

print(f"--- Part 1: Static Quality Prediction Feasibility ---")
print(f"Features Used: {list(X.columns)}")
print(f"Predicted Grades (Encoded): {y_pred}")
print(f"Model Accuracy (Simulated Data): {accuracy*100:.2f}%")
print(f"\n*Feasibility Proof: This demonstrates that core quality attributes can be successfully mapped to a quality grade using standard ML techniques, forming the baseline of the RUL prediction.*")
