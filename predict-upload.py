import joblib
import pandas as pd
import sqlite3

# Load
model = joblib.load('model/model_dropout.pkl')
features = joblib.load('model/features.pkl')
threshold = joblib.load('model/threshold.pkl')

# Data
df = pd.read_csv("data/data.csv", sep=';', encoding='utf-8-sig')

# Validasi
missing_cols = [col for col in features if col not in df.columns]
if missing_cols:
    raise ValueError(f"Missing columns: {missing_cols}")

# Predict
X = df[features]

df['Dropout_Prob'] = model.predict_proba(X)[:, 1]
df['Prediction'] = (df['Dropout_Prob'] > threshold).astype(int)

# Save
conn = sqlite3.connect('dropout_prediction.db')

df.to_sql(
    'student_dropout_prediction',
    conn,
    if_exists='replace',
    index=False
)

conn.close()

print("✅ Prediction saved to SQLite!")