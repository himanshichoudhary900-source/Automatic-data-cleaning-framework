def compare_outliers(iqr_outliers,ml_outliers):
    result = {}
    result["iqr_outliers"]  = iqr_outliers
    result["ml_outliers"] = ml_outliers

    if ml_outliers > iqr_outliers:
        result["method_detected_more"] ="Isolation Forest"
    else :
        result ["method_detected_more"] = "IQR"
    return result