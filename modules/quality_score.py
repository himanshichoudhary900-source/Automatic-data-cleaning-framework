def calculate_quality_score(profile,duplicates_removed , outliers_removed):
    score = 100
    total_missing = sum(profile["missing_values"].values())
    rows = profile["num_rows"]

    missing_penalty = (total_missing / rows) * 20
    duplicate_penalty = duplicates_removed * 2
    outlier_penality = outliers_removed * 1
    score -= (missing_penalty + duplicate_penalty + outlier_penality)
    return max(round(score,2),0)