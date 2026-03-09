def decide_missing_strategy(df, profile,column_types):

    strategies = {}

    for col, missing_percent in profile["missing_percentage"].items():

        if missing_percent > 40:
            strategies[col] = "drop"

        elif df[col].dtype == "categorical":
            strategies[col] = "mode"
        elif column_types[col] == "numeric":
            if missing_percent < 10:
                strategies[col] = "mean"
            else:
                strategies[col] = "median"
        else:
            strategies[col] = "mode"

    return strategies