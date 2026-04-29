import pandas as pd

def prepare_input(user_input, feature_list):
    """
    Convert user input dictionary into DataFrame sesuai fitur model
    """
    
    df = pd.DataFrame([user_input])

    # Pastikan semua kolom ada
    for col in feature_list:
        if col not in df.columns:
            df[col] = 0  # default value

    # Pastikan urutan
    df = df[feature_list]

    return df