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

df = load_dataset("datasets/Titanic-Dataset.csv")
profile = profile_data(df)
df = handle_missing_values(df)
df,dup_removed = remove_duplicates(df)
df,out_removed = remove_outliers(df)
score = calculate_quality_score(profile,dup_removed,out_removed)
report = generate_report(profile,dup_removed,out_removed,score)
column_types = classify_columns(df)
strategies = decide_missing_strategy(df,profile,column_types)
df , cleaning_log = apply_cleaning(df,strategies)
df.to_csv("output/clean_dataset.csv",index = False)
with open("output/data_quality_report.txt","w") as f:
    f.write(report)
with open("output/cleaning_log.txt", "w") as f:
    for line in cleaning_log:
        f.write(line + "\n")
validation = validate_dataset(df)
print(validation)
print("Cleanig completed")