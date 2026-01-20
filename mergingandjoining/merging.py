#pd.merge(df1,df2,on="coulumnname",how="typeofjoin")
import pandas as pd

data = {
    "customer_id": [101, 102, 103, 104, 105],
    "name": ["Ram", "Sita", "Hari", "Gita", "Shyam"]
}
df = pd.DataFrame(data)




orders = {
    "customer_id": [101, 102, 101, 103, 102, 101],
    "order_amount": [2500, 4000, 1800, 3200, 1500, 2700]
}

df_orders = pd.DataFrame(orders)


df_merged=pd.merge(df,df_orders,on="customer_id",how="inner")
print("inner join")
print(df_merged)