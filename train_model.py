import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# Load dataset
df = pd.read_csv("anemia.csv")

# Define features and target correctly
features = ['Gender', 'Hemoglobin', 'MCH', 'MCHC', 'MCV']
target_column = 'Result'

X = df[features]
y = df[target_column]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train a model (Logistic Regression for simplicity)
model = LogisticRegression(max_iter=500)
model.fit(X_train_scaled, y_train)

# Save model + scaler + feature names
joblib.dump(model, "anemia_model.pkl")
joblib.dump(scaler, "anemia_scaler.pkl")
joblib.dump(features, "anemia_features.pkl")

print("✅ Model, scaler, and feature list saved successfully!")
