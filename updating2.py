import pandas as pd

data = {
    "name": ["Ram", "Sita", "Hari", "Gita", "Shyam"],
    "age": [22, 25, 30, 28, 35],
    "salary": [25000, 30000, 45000, 40000, 60000],
    "performance_score": [75, 88, 65, 80, 90]
}

df = pd.DataFrame(data)
print(df)

#increase salary by 10 percent
df["salary"]=df["salary"]*1.10
print(df)