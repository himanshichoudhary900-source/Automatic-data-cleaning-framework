from modules.data_loader import load_dataset
from modules.data_profiler import profile_data
from modules.missing_handler import handle_missing_values
from modules.duplicate_handler import remove_duplicates
from modules.outlier_detector import remove_outliers
from modules.report_generator import generate_report
from modules.quality_score import calculate_quality_score
from modules.outlier_detector import remove_outliers

df = load_dataset("datasets/Titanic-Dataset.csv")
profile = profile_data(df)
df = handle_missing_values(df)
df,dup_removed = remove_duplicates(df)
df,out_removed = remove_outliers(df)
score = calculate_quality_score(profile,dup_removed,out_removed)
report = generate_report(profile,dup_removed,out_removed,score)
df.to_csv("output/clean_dataset.csv",index = False)
with open("output/data_quality_report.txt","w") as f:
    f.write(report)
print("Cleanig completed")