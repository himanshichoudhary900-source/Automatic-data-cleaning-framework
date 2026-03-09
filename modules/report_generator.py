def generate_report(profile, dup_removed, out_removed, score, validation, consistency_issues, constant_cols,skewed_cols,low_variance_cols,comparison):
    report = []
    report.append("Data Quality Report\n")
    report.append(f"Rows :{profile['num_rows']}")
    report.append(f"Columns :{profile['num_columns']}\n")
    report.append("Missing values: ")
    for col,val in profile["missing_values"].items():
        report.append(f"{col}:{val} missing ->median/mode used")
    report.append(f"\n Duplicated Removed :{dup_removed}")
    report.append(f"Outliers Removed:{out_removed}")
    report.append(f"\n Final Data Quality Score : {score}/100")
    report.append("\n validation results :")
    report.append(f"Remaining Missing Values: {validation['remaining_missing']}")
    report.append(f"Duplicate Rows After Cleaning: {validation['duplicate_rows']}")
    report.append(f"Final Rows: {validation['final_rows']}")
    report.append(f"Final Columns: {validation['final_columns']}")
    report.append("\n Consistency Issues:")
    report.append("\nSkewed Columns:")
    for col in skewed_cols:
        report.append(col)
    report.append("\n Removed Low Variance Columns:")
    for col in low_variance_cols:
        report.append(col)
    for issue in consistency_issues :
        report.append(issue)
    report.append("\n Removed Constant Columns:")
    for col in constant_cols:
        report.append(col)
    return "\n".join(report)
    report.append("\nOutlier Detection Comparison:")
    report.append(f"IQR Outliers Detected: {comparison['iqr_outliers']}")
    report.append(f"ML Outliers Detected: {comparison['ml_outliers']}")
    report.append(f"More Sensitive Method: {comparison['method_detected_more']}")