import pandas as pd

columns = pd.read_csv('abalone.names', header=None)
# Read data
df = pd.read_csv("abalone.data", header=None, names=columns)

# Save to CSV
df.to_csv("abalone.csv", index=False)