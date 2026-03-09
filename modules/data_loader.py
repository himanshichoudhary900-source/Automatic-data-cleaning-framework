import pandas as pd
def load_dataset(path):
    try:
        df = pd.read_csv(path)
        print("Dataset Loaded successfully")
        return df
    except Exception as e:
        print("Error loading dataset:",e)
        return None