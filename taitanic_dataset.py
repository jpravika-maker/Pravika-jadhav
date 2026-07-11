import pandas as pd

data = {
    "PassengerId": [1, 2, 3, 4, 5],
    "Survived": [0, 1, 1, 1, 0],
    "Pclass": [3, 1, 3, 1, 3],
    "Name": ["John", "Mary", "Anna", "Peter", "David"],
    "Sex": ["male", "female", "female", "male", "male"],
    "Age": [22, 38, 26, 35, 28],
    "Fare": [7.25, 71.28, 7.92, 53.10, 8.05]
}

df = pd.DataFrame(data)
df.to_csv("titanic.csv", index=False)

print("Titanic dataset created successfully!")