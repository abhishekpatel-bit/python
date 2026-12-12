import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#1.Create a Pandas DataFrame containing the following columns:
#    - Patient_Name
#    - Age
#    - Treatment_Cost
#    - Days_Admitted
#    - Recovery

data = {
         "patients" :['Aman', 'Riya', 'Karan', 'Neha', 'Rahul',
            'Priya', 'Ankit', 'Sneha', 'Rohit', 'Pooja'],
         "age" : [25, 32, 45, 60, 28, 55, 40, 35, 65, 22],
         "treatment_cost" :[5000, 8000, 12000, 20000, 6000,
                  15000, 10000, 7000, 25000, 4000],
         "days_admitted" : [2, 4, 7, 10, 3, 8, 5, 3, 12, 2],
         "recovery" : [90, 85, 75, 60, 95, 70, 80, 88, 55, 98]
}

df = pd.DataFrame(data)
# print(df)

#2. Display the first five records and the last five records.
#print(df.tail())

#3. Display the shape, column names, and data types of the DataFrame.
# print(df.shape)
# print(df.dtypes)
# print(df.columns)

#4.Add a new column named "Age_Group" using the following conditions:
#    - Age below 30: Young
#    - Age between 30 and 50 (inclusive): Adult
#    - Age above 50: Senior

# df["age_Group"] = np.where(
# df["age"] < 30,"Young",
# np.where(df["age"] > 50,"Senior","Adult"))
# df["City"] = "Sagar"
# print(df)

#5. Add a new column named "Status" using the following conditions:
#    - Recovery greater than or equal to 80%: Good
#    - Recovery below 80%: Needs Attention

# df["status"] = np.where(df["recovery"] >= 80,"Good","Need_Attention")
# print(df)

#6.Display all patients whose treatment cost is greater than ₹10,000.
cost_patient =df[df["treatment_cost"] > 10000] 
print(cost_patient)

#7. Display all patients who were admitted for more than five days.
#print(df[df["days_admitted"] > 5])

#8. Sort the DataFrame according to treatment cost in descending order.
#print(df.sort_values("treatment_cost",ascending=False))
# largest to smallest

#9. Display the top three patients with the highest recovery percentage.
#print(df.sort_values("recovery",ascending=False).head(3))


#10. Calculate the average treatment cost for each age group using the "groupby()" function.
# df["age_Group"] = np.where(
#     df["age"] < 30,"Young",
#       np.where(df["age"] > 50,"Senior", "Adult")
#       )
# avg_Treatcost = df.groupby("age_Group")["treatment_cost"].mean()
# print(avg_Treatcost)

