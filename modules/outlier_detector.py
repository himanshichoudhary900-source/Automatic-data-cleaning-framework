import numpy as np
from sklearn.ensemble import IsolationForest
def remove_outliers(df):
    numeric_cols = df.select_dtypes(include=np.number)
    model = IsolationForest(contamination = 0.05 ,random_state = 42)
    preds = model.fit_predict(numeric_cols.values)
    outliers = (preds == -1).sum()
    df_clean = df[preds != -1]
    return df_clean , outliers