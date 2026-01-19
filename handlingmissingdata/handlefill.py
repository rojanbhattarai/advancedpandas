import pandas as pd

data = {
    "name": ["Ram",None, "Hari", "Gita", "Shyam"],
    "age": [22, None, 30, 28, 35],
    "salary": [25000, None, 45000, 40000, 60000],
    "performance_score": [75, None, 65, 80, 90]
}

df = pd.DataFrame(data)
print(df)

df["age"].fillna(df["age"].mean(), inplace=True)
df["salary"].fillna(df["salary"].mean(), inplace=True)
df["performance_score"].fillna(df["performance_score"].mean(), inplace=True)
print(df)