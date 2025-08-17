import numpy as np
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import os

def encode_sex(sex):
    return 1 if sex.strip().upper() == 'M' else 0

def encode_chest_pain_type(cpt):
    mapping = {'ATA': 0, 'NAP': 1, 'ASY': 2, 'TA': 3}
    return mapping.get(cpt.strip().upper(), 0)

def encode_resting_ecg(ecg):
    mapping = {'NORMAL': 0, 'ST': 1, 'LVH': 2}
    return mapping.get(ecg.strip().upper(), 0)

csv_path = os.path.join(os.path.dirname(__file__), "heart.csv")

X = []
y = []
with open(csv_path, "r") as f:
    import csv
    reader = csv.DictReader(f)
    for row in reader:
        age = int(row["Age"])
        sex = encode_sex(row["Sex"])
        chest_pain_type = encode_chest_pain_type(row["ChestPainType"])
        resting_bp = int(row["RestingBP"])
        cholesterol = int(row["Cholesterol"])
        resting_ecg = encode_resting_ecg(row["RestingECG"])
        label = int(row["HeartDisease"])
        X.append([age, sex, chest_pain_type, resting_bp, cholesterol, resting_ecg])
        y.append(label)

X = np.array(X)
y = np.array(y)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

model_path = os.path.join(os.path.dirname(__file__), "heart_disease_model.pkl")
with open(model_path, "wb") as f:
    pickle.dump(model, f)

print("Accuracy:", accuracy)
print("Model saved to:", model_path)