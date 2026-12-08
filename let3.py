import pandas as pd

data = [
    {"Name":"Aman","Marks":80,"Age":21},
    {"Name":"Riya","Marks":97,"Age":22},    
    {"Name":"Rahul","Marks":90,"Age":20}
]

df = pd.DataFrame(
    data,
    index=["rank1","rank2","rank3"]
)
print(df)
print(df.loc["rank1"]) # first row of data frame

df.index = ["rank1","rank2","rank3"]
print(df.loc["rank1"]) # first row of data frame


print(df.loc["rank1","Marks"]) # first row and first column of data frame