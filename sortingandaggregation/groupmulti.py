import pandas as pd

data = {
    "name": ["Ram", "Sita", "Hari", "Gita", "Shyam"],
    "age": [25, 30, 25, 32, 27],
    "salary": [30000, 45000, 40000, 50000, 35000]
}

df = pd.DataFrame(data)


grouped= df.groupby(["age","name"])["salary"].sum()
print(grouped)