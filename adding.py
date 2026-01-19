import pandas as pd

data = {
    "name": ["Ram", "Sita", "Hari", "Gita", "Shyam"],
    "age": [22, 25, 30, 28, 35],
    "salary": [25000, 30000, 45000, 40000, 60000],
    "performance_score": [75, 88, 65, 80, 90]
}

df = pd.DataFrame(data)
print(df)

df["Bonus"]=df["salary"]*0.1
print(df)

#using insert()  method
#df.insert(loc, coulumn name, list)
df.insert(0,"id",[1,2,3,4,5])
print(df)