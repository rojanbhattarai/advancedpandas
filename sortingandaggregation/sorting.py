#sorting in one coulumn sort_values()
#df.sort_values(by="Column Name", true/false, inplace=true)
import pandas as pd

data = {
    "name": ["Ram", "Sita", "Hari", "Gita", "Shyam"],
    "age": [25, 30, 28, 32, 27],
    "salary": [30000, 45000, 40000, 50000, 35000]
}

df = pd.DataFrame(data)
print(df)

print("sorted age by descending order")
df.sort_values(by="age", ascending=False ,inplace=True)
print(df)