import pandas as pd

data = {
    "name": ["Ram", "Sita", "Hari", "Gita", "Shyam"],
    "age": [22, 25, 30, 28, 35],
    "salary": [25000, 30000, 45000, 40000, 60000],
    "performance_score": [75, 88, 65, 80, 90]
}

df = pd.DataFrame(data)
print(df)

#.loc[]
#df.loc[row index, "coulumn name"]= new value

df.loc[0,"salary"]=50000
print(df)