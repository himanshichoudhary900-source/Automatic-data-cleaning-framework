def apply_cleaning(df , strategies):
    log = []
    for col , strategy in strategies.items():
        if strategy == "drop":
            df.drop(columns=[col],inplace=True)
            log.append(f"{col}->dropped (high missing values)")

        elif strategy == "mode":
            df[col].fillna(df[col].mode()[0],inplace  =True)
            log.append(f"{col}->mode imputation")

        elif strategy == "median":
            df[col].fillna(df[col].median() , inplace = True)
            log.append(f"{col}->Median imputation")
        
        elif strategy == "mean":
            df[col].fillna(df[col].mean(),inplace = True)
            log.append(f"{col} ->mean imputation")
    return df, log