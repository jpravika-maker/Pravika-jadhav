import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import r2_score

print("Loading dataset...")

df = pd.read_csv("car_data.csv")

print(df.head())

# Remove Car Name
df = df.drop("Car_Name", axis=1)

X = df.drop("Selling_Price", axis=1)
y = df["Selling_Price"]

categorical = [
    "Fuel_Type",
    "Seller_Type",
    "Transmission"
]

numeric = [
    "Year",
    "Present_Price",
    "Kms_Driven",
    "Owner"
]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            categorical
        )
    ],
    remainder="passthrough"
)

model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(random_state=42))
])

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model.fit(X_train, y_train)

pred = model.predict(X_test)

score = r2_score(y_test, pred)

print("Model Score:", score)

os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/car_price_model.pkl")

print("Model Saved Successfully")