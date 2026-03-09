def detect_constant_columns(df):
    constant_cols = []
    for col in df.columns:
        if df[col].nunique() <= 1:
            constant_cols.append(col)
    return constant_cols
def remove_constant_columns(df,constant_cols):
    df = df.drop(columns = constant_cols)
    return df

def detect_skewed_columns(df, threshold = 1):
    skewed_cols = []
    numeric_df = df.select_dtypes(include = "number")
    skew_values = numeric_df.skew()
    for col, value in skew_values.items():
        if abs(value) > threshold:
            skewed_cols.append(col)
    return skewed_cols

def detect_low_variance_columns(df,threshold = 0.01):
    low_variance_cols = []
    numeric_df = df.select_dtypes(include = "number")
    variance_values = numeric_df.var()
    for col,value in variance_values.items():
        if value < threshold:
            low_variance_cols.append(col)
    return low_variance_cols

def remove_low_variance_columns(df , low_variance_cols):
    df = df.drop(columns=low_variance_cols)
    return df