import os

import seaborn as sns

iris = sns.load_dataset('iris')
# Ensure folder exists
out_path = "../polars_user_guide/data/iris.csv"
os.makedirs(os.path.dirname(out_path), exist_ok=True)

# Save to CSV
iris.to_csv(out_path, index=False)