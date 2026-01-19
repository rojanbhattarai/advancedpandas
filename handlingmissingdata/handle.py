import pandas as pd

data = {
    "name": ["Ram",None, "Hari", "Gita", "Shyam"],
    "age": [22, None, 30, 28, 35],
    "salary": [25000, None, 45000, 40000, 60000],
    "performance_score": [75, None, 65, 80, 90]
}

df = pd.DataFrame(data)
print(df)

df.dropna(axis=0, inplace=True)
print(df)

