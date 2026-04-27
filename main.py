
import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def evaluate(df):
    total = df.shape[0] * df.shape[1]
    missing = df.isna().sum().sum()
    duplicates = df.duplicated().sum()
    return {
        "taux_exhaustivite": (total-missing)/total*100,
        "duplicates": duplicates
    }

if __name__ == "__main__":
    df = load_data("data/data.csv")
    print(evaluate(df))
