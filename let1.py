import pandas as pd

data = [
    ["Aman",21,80],
    ["Riya",22,97],
    ["Rahul",20,90]
]

df = pd.DataFrame(
    data,
    columns=["Name","Age","Marks"]
)

print(df )