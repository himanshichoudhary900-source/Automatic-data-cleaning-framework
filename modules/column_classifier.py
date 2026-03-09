def classify_columns(df):
    column_types = {}
    for col in df.columns:
        if df[col].dtype == "object":
            column_types[col] = "categorical"
        elif df[col].dtype == "bool":
            column_types[col] = "boolean"
        else:
            column_types[col] = "numeric"
    return  column_types