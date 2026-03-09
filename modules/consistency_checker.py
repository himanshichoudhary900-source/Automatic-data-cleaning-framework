import numpy as np
def check_consistency(df):
    issues = []
    numeric_cols = df.select_dtypes(include=np.number).columns
    for col in numeric_cols:
        if(df[col] < 0).any():
            issues.append(f"{col}->negative values detected")
    return issues