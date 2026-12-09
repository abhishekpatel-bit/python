import pandas as pd

data = {
    "Name":["shiv","om","ganesh", "krishna", "laxman"],
    "Age":[21, 22, 28, 43, 26],
    "Marks":[76, 83, 89, 78, 92],
    "Branch":["CSE","ECE","MECH", "Civil", "EEE"]

}
df =pd.DataFrame(data)
print(df)

print(df.head(5)) 
print(df.tail(3)) 

print(df.describe()) # total no. & column

print(df.ndim)

print(df.shape)

print(df.isnull) # check null values




