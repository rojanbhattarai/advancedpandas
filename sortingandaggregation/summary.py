import pandas as pd

data = {
    "name": ["Ram", "Sita", "Hari", "Gita", "Shyam"],
    "age": [25, 30, 28, 32, 27],
    "salary": [30000, 45000, 40000, 50000, 35000]
}

df = pd.DataFrame(data)
print(df)

avg_salary= df["salary"].mean()
print(f"the average salary is {avg_salary}")