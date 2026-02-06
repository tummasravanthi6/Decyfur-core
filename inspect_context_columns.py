import pandas as pd

df = pd.read_csv("data/derived/context_metrics.csv")
print("Columns in CSV:", df.columns.tolist())
