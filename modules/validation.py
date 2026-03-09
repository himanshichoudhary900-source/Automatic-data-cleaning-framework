def validate_dataset(df):
    report = {}
    report["remaining_missing"] = df.isnull().sum().sum()
    report["duplicate_rows"] = df.duplicated().sum()
    report["final_rows"] = df.shape[0]
    report["final_columns"] = df.shape[1]
    return report