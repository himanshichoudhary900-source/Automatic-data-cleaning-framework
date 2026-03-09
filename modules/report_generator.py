def generate_report(profile , duplicates_removed , outliers_removed,score):
    report = []
    report.append("Data Quality Report\n")
    report.append(f"Rows :{profile['num_rows']}")
    report.append(f"Columns :{profile['num_columns']}\n")
    report.append("Missing values: ")
    for col,val in profile["missing_values"].items():
        report.append(f"{col}:{val} missing ->median/mode used")
    report.append(f"\n Duplicated Removed :{duplicates_removed}")
    report.append(f"Outliers Removed:{outliers_removed}")
    report.append(f"\n Final Data Quality Score : {score}/100")
    return "\n".join(report)