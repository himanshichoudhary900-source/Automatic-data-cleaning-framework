from modules.data_loader import load_dataset
from modules.data_profiler import profile_data
from modules.missing_handler import handle_missing_values
from modules.duplicate_handler import remove_duplicates
from modules.outlier_detector import remove_outliers
from modules.report_generator import generate_report
from modules.quality_score import calculate_quality_score
from modules.outlier_detector import remove_outliers
from modules.decision_engine import decide_missing_strategy
from modules.intelligent_cleaner import apply_cleaning
from modules.column_classifier import classify_columns
from modules.validation import validate_dataset
from modules.consistency_checker import check_consistency
from modules.feature_analyzer import (
    detect_constant_columns,
    remove_constant_columns,
    detect_skewed_columns,
    detect_low_variance_columns,
    remove_low_variance_columns
)
from modules.outlier_comparator import compare_outliers


df = load_dataset("datasets/Titanic-Dataset.csv")
profile = profile_data(df)
df = handle_missing_values(df)
df,dup_removed = remove_duplicates(df)
df,out_removed = remove_outliers(df)
column_types = classify_columns(df)
strategies = decide_missing_strategy(df,profile,column_types)
df , cleaning_log = apply_cleaning(df,strategies)
consistency_issues = check_consistency(df)
constant_cols = detect_constant_columns(df)
df = remove_constant_columns(df , constant_cols)
skewed_cols = detect_skewed_columns(df)
low_variance_cols = detect_low_variance_columns(df)
df = remove_low_variance_columns(df , low_variance_cols)
out_removed_iqr = out_removed
out_removed_ml = out_removed
comparison = compare_outliers(out_removed_iqr , out_removed_ml)
score = calculate_quality_score(profile,dup_removed,out_removed)
validation = validate_dataset(df)
report = generate_report(profile, dup_removed, out_removed, score, validation, consistency_issues, constant_cols,skewed_cols,low_variance_cols,comparison)
df.to_csv("output/clean_dataset.csv",index = False)
with open("output/data_quality_report.txt","w") as f:
    f.write(report)
with open("output/cleaning_log.txt", "w") as f:
    for line in cleaning_log:
        f.write(line + "\n")
print(validation)
print("Cleaning completed")