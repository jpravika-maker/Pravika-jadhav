from ucimlrepo import fetch_ucirepo
import pandas as pd
import os

# Download Iris dataset
iris = fetch_ucirepo(id=53)

# Features
X = iris.data.features

# Target
y = iris.data.targets

# Combine features and target
df = pd.concat([X, y], axis=1)

# Create data folder
os.makedirs("data", exist_ok=True)

# Save as CSV
df.to_csv("data/iris_dataset.csv", index=False)

print("Dataset saved successfully!")
print(df.head())