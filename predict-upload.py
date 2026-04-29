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

df['Prediction_Label'] = df['Prediction'].map({
    1: 'Predicted Dropout',
    0: 'Predicted Graduate'
})

# Context
# Bedakan data historis vs yang perlu diprediksi
df['Data_Type'] = df['Status'].apply(
    lambda x: 'Historical' if x in ['Dropout', 'Graduate'] else 'Active (Enrolled)'
)

# Jelaskan fungsi prediksi
df['Prediction_Context'] = df['Status'].apply(
    lambda x: 'Model Evaluation'
    if x in ['Dropout', 'Graduate']
    else 'Early Warning Prediction'
)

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