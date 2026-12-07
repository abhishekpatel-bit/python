import pandas as pd
#Data Frame
data = {
    "Name":["Abhi","Ram","Rahul", "Krish"],
    "Age":[21, 22, 12, 43],
    "Marks":[76, 83, 99, 78],
    "Branch":["CSE","ECE","MECH", "Civil"]
}
df =pd.DataFrame(data)
print(df)

# properties of Data Frame#

#print(df.values) # values of data frame
#print(df.shape) # shape of data frame
#print(df.size) # size of data frame
#print(df.ndim) # dimension of data frame
#print(df.columns) # column names of data frame
#print(df.index) # index of data frame
#print(df.dtypes) # data types of data frame
#print(df.info()) # information of data frame
#print(df.describe()) # statistical summary of data frame
#print(df.head(1)) # first 2 rows of data frame
#print(df.tail(1)) # last 2 rows of data frame

#print(df.iloc[0]) # first row of data frame
#print(df.iloc[1]) # second row of data frame

#print(df.iloc[0:2]) # first 2 rows of data frame


