import numpy as np

# Project Tasks

# Task 1. Display the sales data along with its shape, size, ndim, and dtype

sales = np.array([
    [101 , 102 , 103],
    [106 , 105 ,104],
    [109 , 304 , 203]
])
print(sales.shape)
print(sales.size)
print(sales.ndim)
print(sales.dtype)

# Task 2. Calculate the total revenue of the month (sum of all 30 days).
sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])

print(np.sum(sales))

# Task 3. Calculate the average daily sales.    
print(np.average(sales))

# Task 4. Find the best sales day — display both the day number (index) and the sales value (use argmax).
best_index = np.argmax(sales)
best_value = sales[best_index]
print("best day index :=" ,best_index)
print("best sales value :=" ,best_value)

# Task 5. Find the worst sales day — display both the day number (index) and the sales value (use argmin).
best_index = np.argmin(sales)
best_value = sales[best_index]
print("best index is :=",best_index)
print("best value is :=",best_value)

# Task 6. Count how many days had sales ABOVE the monthly average (use boolean indexing)
sales = np.array([
    120, 150, 180, 90, 200,
    160, 140, 220, 110, 170
])
sales_avg = np.mean(sales)
above_monthly = sales[sales > sales_avg]
print("sales avg is :=",sales_avg)
print("above monthly is :=",above_monthly)
print(len(above_monthly))

# Task 7. Days with sales below 20,000 are considered 'Slow Days'. Count how many Slow Days occurred this month\]
salary = np.array([
    [10000 , 20000 , 30000],
    [80000 , 10000 , 70000]
])
salary_below = salary[salary < 20000]
print("below salary is :=" , salary_below)
print(len(salary_below))

# Task 8. Filter and display all sales values that fall between 20,000 and 35,000 (use the & operator
sales_values = np.array([
    12000 , 13000, 14000 , 50000 , 40000 , 30000 , 21000 , 25000
])
filtered = sales_values[(sales_values > 20000) & (sales_values < 30000)]
print(filtered)

# Task 9. Display all days where sales were either below 10,000 OR above 40,000 (use the | operator)
sales = np.array([
    10000 , 12000 , 14000, 35000 , 26000 , 49000
])
sales_days = sales[(sales > 10000) | (sales < 40000)]
print("sales is :=",sales_days)
print(len(sales_days)) 

# Task 10. Using np.where(), create a label array : if sales >= 30,000 mark the day as 'Target Achieved', otherwise 'Target Missed'. Count how many days achieved the target.
salary = np.array([
    10000 , 20000 , 40000 , 60000 , 50000
])
sales = np.where
(
    salary >= 30000,
    "target archieved",
    "target missed"
)
print(sales)
# print(np.count)

# Task 11. Compare the first 15 days vs the last 15 days — which half of the month generated more revenue? (Use slicing + sum.)
sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])
first_15 = sales[:15]
last_15 = sales[15:]

first_rev = np.sum(first_15)
last_rev = np.sum(last_15)

print("first 15 days revenue:", first_rev)
print("last 15 days revenue:=" , last_rev)

# task 12  Sort the sales in descending order and display the Top 5 best sales days
sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])
sort_sales = np.sort(sales)[::-1]
print(sort_sales)

print(sort_sales[:5])

# Task 13. Sort the sales in ascending order and display the Bottom 3 worst sales days
sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])
sales_asc = np.sort(sales)
print(sales_asc)
print(sales_asc[:3])

# Task 14. The store adds 5% GST on all sales. Create a new array with GST-inclusive values (use broadcasting — no loops allowed
sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])
sales_sum = np.sum(sales)
sales_GST = (sales * 1.05)
print(sales_GST)

# Task 15. Every alternate day (day 1, 3, 5, ...) the store ran an advertisement. Extract the sales of these alternate days using step slicing, and calculate their average. Compare it with the average of the non-advertisement days — did the advertisement work?
sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])
days = np.arange(1,31)
print(days)
alternate_sales = sales[0::2]
nonalternate_sales = sales[1::2]

alt_avg = np.mean(alternate_sales)
non_alt_avg = np.mean(nonalternate_sales)

print("alternate days :=" , alternate_sales)
print("nonalternate days" , nonalternate_sales)

print("alternate avg is :=",alt_avg)
print("nonalternate avg is :=",non_alt_avg)

# Task 16. Replace all sales values below 10,000 with exactly 10,000 (assume a minimum guaranteed franchise income) using np.where(). Recalculate the new total revenue and compare it with the original.
sales = np.array([
    10000 , 20000 , 40000 , 60000 , 50000
])
replace_sales = np.where(
    sales < 10000,
    10000,
    sales
)

print("sales is :=" , sales)
print("replace sales is" , replace_sales)

original_total = np.sum(sales)
replace_total = np.sum(sales)

print("original total is :=" , original_total)
print("replace total is :=" , replace_total)

# Task 17. Reshape the 30-day sales array into a 6x5 matrix (6 weeks x 5 working days). Calculate the total sales of each week (use axis)
sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])
total_sum = sales.reshape(6 , 5)
print(np.sum(total_sum , axis = 0))
print(np.sum(total_sum , axis = 1))

# Task 18. From the same 6x5 matrix, find the average sales for each weekday column — which weekday performs best?
sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])
total_sum = sales.reshape(6 , 5)

week_avg = np.average(total_sum , axis = 0)


print("total sum is :=",total_sum)
print("first row ave is :=",week_avg)

best_day = np.argmax(week_avg)

