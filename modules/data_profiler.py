def profile_data(df):
    report = {}
    report["num_rows"] = df.shape[0]
    report["num_columns"] = df.shape[1]
    report["column_types"] = df.dtypes.astype(str).to_dict()
    report["missing_values"] = df.isnull().sum().to_dict()
    report["missing_percentage"]=((df.isnull().sum()/len(df))*100).round(2).to_dict()
    report["unique_values"] = df.nunique().sum()
    report["duplicate_rows"] = df.duplicated().sum()
    report["statistics"] = df.describe().to_dict()
    return report 