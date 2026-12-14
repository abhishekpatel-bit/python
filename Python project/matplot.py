import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Order_ID': range(101, 121),

    'Customer': [
        'Aman', 'Riya', 'Karan', 'Neha', 'Rahul',
        'Priya', 'Ankit', 'Sneha', 'Rohit', 'Pooja',
        'Aman', 'Riya', 'Karan', 'Neha', 'Rahul',
        'Priya', 'Ankit', 'Sneha', 'Rohit', 'Pooja'
    ],
    'Product': [
        'Laptop', 'Mobile', 'Tablet', 'Laptop', 'Headphone',
        'Mobile', 'Laptop', 'Tablet', 'Mobile', 'Headphone',
        'Tablet', 'Laptop', 'Mobile', 'Headphone', 'Laptop',
        'Tablet', 'Mobile', 'Laptop', 'Headphone', 'Tablet'
    ],
    'Category': [
        'Electronics', 'Electronics', 'Electronics',
        'Electronics', 'Accessories', 'Electronics',
        'Electronics', 'Electronics', 'Electronics',
        'Accessories', 'Electronics', 'Electronics',
        'Electronics', 'Accessories', 'Electronics',
        'Electronics', 'Electronics', 'Electronics',
        'Accessories', 'Electronics'
    ],
    'Quantity': [
        2, 1, 3, 1, 4, 2, 1, 2, 3, 5,
        2, 1, 2, 3, 1, 4, 2, 1, 2, 3
    ],
    'Price': [
        50000, 20000, 15000, 55000, 2000,
        22000, 48000, 14000, 21000, 1500,
        16000, 52000, 23000, 2500, 51000,
        13000, 19000, 60000, 1800, 17000
    ],
    'Discount': [
        10, 5, 0, 15, 10, 5, 20, 10, 0, 5,
        15, 10, 5, 0, 10, 20, 5, 15, 10, 0
    ],
    'Rating': [
        4.5, 4.0, 3.5, 4.8, 4.2, 4.1, 3.8,
        4.6, 3.9, 4.3, 4.0, 4.7, 4.2, 3.8,
        4.9, 4.1, 4.4, 4.6, 4.0, 3.7
    ],
    'Payment_Mode': [
        'UPI', 'Card', 'Cash', 'UPI', 'Card',
        'UPI', 'Cash', 'Card', 'UPI', 'Cash',
        'Card', 'UPI', 'UPI', 'Cash', 'Card',
        'UPI', 'Card', 'Cash', 'UPI', 'Card'
    ],
    'Delivery_Days': [
        3, 5, 7, 4, 2, 6, 8, 3, 5, 2,
        4, 3, 6, 5, 4, 7, 3, 5, 2, 6
    ]
}

df = pd.DataFrame(data)

#1.Convert all numerical columns into NumPy arrays.
# quantity = np.array(df["Quantity"])
# price = np.array(df["Price"])
# discount = np.array(df["Discount"])
# rating = np.array(df["Rating"])
# deliveryDays = np.array(df["Delivery_Days"])


#2.Calculate the total quantity of products sold.
# sold_Product = np.array(df["Quantity"])
# print(np.sum(sold_Product))

# #3.Calculate the total revenue before discount.
# revenue = np.array(df["Price"])
# print(np.sum(revenue))

#4.Calculate the discount amount for every order.
# price = np.array(df["Price"])
# discount = np.array(df["Discount"])
# amount_Discount = np.array(price*discount/100)
# # print(amount_Discount)

# #5.Calculate the final revenue after applying discounts.
# after_Discount = np.array(price-amount_Discount)
# print(after_Discount)

# 6. Find the order with the maximum and minimum revenue.
# quantity = np.array(df["Quantity"])
# price = np.array(df["Price"])
# discount = np.array(df["Discount"])
# amount_Discount = np.array(price*discount/100)
# after_Discount = np.array(price-amount_Discount)
# revenue_afterDiscount = np.array(after_Discount * quantity )
# print(revenue_afterDiscount)
# print(revenue_afterDiscount.max())
# print(revenue_afterDiscount.min())

# 7. Calculate the mean, median, variance and standard deviation of final revenue.
# print(np.mean(revenue_afterDiscount))
# print(np.median(revenue_afterDiscount))
# print(revenue_afterDiscount.var())
# print(revenue_afterDiscount.std())

# 8. Identify orders having a rating greater than the average rating.
# avgRating = np.average(df["Rating"])
# print(df[df["Rating"] > avgRating])

# 9. Find orders with delivery time greater than 5 days.
# print(df[df["Delivery_Days"] > 5])

# 10. Calculate the percentage of orders having a rating below 4.
# ratingBelow4 = np.array(df["Rating"] < 4)
# total = np.sum(ratingBelow4)
# print(total/len(df["Rating"]) * 100)

# 11. Use "np.where()" to classify delivery performance:
#     - 1–3 days: Fast
#     - 4–5 days: Average
#     - More than 5 days: Slow
df["Performance"] = np.where(df["Delivery_Days"] < 4 ,"Fast",np.where(df["Delivery_Days"] <= 5, "Average","Slow"))
print(df)
