import pandas as pd
import numpy as np

df = pd.read_csv("food_delivery.csv") #read csv file
#print(df)  #print csv file data.

#1.Convert the Order_Amount column into a NumPy array.
# orderAmount = np.array(df["Order_Amount"]) #convert in array
# print(orderAmount)

#2.Calculate the total and average order amount.
# orderAmount = np.array(df["Order_Amount"])
# print(np.average(orderAmount))

#3.Find the maximum and minimum order amount.
# print(np.max(orderAmount))
# print(np.min(orderAmount))

#4.Calculate the standard deviation and variance.
# print(np.var(orderAmount))
# print(np.std(orderAmount))

#5.Calculate the average delivery time.
# print(np.average(df["Delivery_Time"]))

#6.Count the number of orders with a rating of 4 or above.
# order = np.array(df["Order_ID"])
# rating = np.array(df["Rating"])
# aboveRating = np.where(rating >= 4)
# print(len(aboveRating[0]))

#7.Find all orders where the delivery time exceeds 40 minutes.
# print(df[df["Delivery_Time"] > 40])

#8.Calculate the percentage of customers who gave a 5-star rating.
# fiveStar = np.array(np.where(df["Rating"] == 4))
# numFive = len(fiveStar[0])
# Rating = np.array(df["Rating"])
# numRating = len(Rating)
# print(round((numFive/numRating)*100,4))

#9.Identify orders whose amount is greater than the average order amount.
orderAmount = np.array(df["Order_Amount"])
average = np.average(orderAmount)
print(df[df["Order_Amount"] > average])