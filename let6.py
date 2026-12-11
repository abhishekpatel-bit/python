import pandas as pd

data = {
    "Name": [
        "Abhishek", "Rahul", "Aman", "Priya", "Ankit",
        "Sneha", "Amit", "Rohan", "Anjali", "Karan",
        "Akash", "Neha", "Arjun", "Pooja", "Mohit"
    ],
    "Age": [
        19, 20, 19, None, 21,
        20, None, 19, 20, 21,
        19, None, 20, 19, 21
    ],
    "Marks": [
        95, 85, 72, 65, 88,
        45, 38, 90, 78, 32,
        82, 17, 99, 55, 70
    ]
}

df = pd.DataFrame(data)

df.to_excel("students.xlsx", index=False)

print("Student data created successfully!")
print(df)

print(df.iloc[0:3])

df["Updated Marks"] = df["Marks"] + 5
print(df)

print(df[df["Marks"].between(17, 90)])

print(df[df["Name"].str.startswith("A", na=False)])

df["Age"] = df["Age"].fillna(20)
print(df)


df["Result"] = df["Marks"].apply(
    lambda x: "PASS" if x >= 40 else "FAIL"
)
print(df)

df["Grade"] = df["Marks"].apply(
    lambda x: "A" if x >= 90
    else "B" if x >= 80
    else "C" if x >= 70
    else "D"
)

print(df)

print(df[df["Grade"].isin(["A", "B"])])

topper = df.loc[df["Marks"].idxmax()]

print("Topper Name:", topper["Name"])
print("Percentage:", topper["Marks"], "%")

print("Average Marks:", df["Marks"].mean())
df["Average Marks"] = df[["Maths", "Science", "English"]].mean(axis=1)
print(df[["Name", "Average Marks"]])