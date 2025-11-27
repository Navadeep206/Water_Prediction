import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle
from pathlib import Path

# Sample synthetic dataset (replace with real data if available)
data = {
    "ph": [7.0, 6.5, 8.1, 5.0, 9.0, 7.2, 6.8, 8.3],
    "hardness": [150, 200, 250, 300, 180, 220, 210, 260],
    "solids": [500, 600, 700, 800, 550, 620, 720, 780],
    "chloramines": [8, 7, 6, 10, 9, 7, 8, 6],
    "conductivity": [400, 450, 500, 550, 470, 430, 520, 580],
    "safe": [1, 1, 0, 0, 0, 1, 1, 0]  # 1 = Pure, 0 = Impure
}

df = pd.DataFrame(data)

X = df.drop("safe", axis=1)
y = df["safe"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model next to this file
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "water_model.pkl"

with MODEL_PATH.open("wb") as f:
    pickle.dump(model, f)

print(f"Model trained and saved to {MODEL_PATH}")
