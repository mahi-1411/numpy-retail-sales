
import numpy as np

# Project Tasks

# Task 1. Display the sales data along with its shape, size, ndim, and dtype

sales = np.array([
    [101, 102, 103],
    [106, 105, 104],
    [109, 304, 203]
])

print("\nTASK 1")
print("Sales Data:", sales)
print("Shape:", sales.shape)
print("Size:", sales.size)
print("Dimensions:", sales.ndim)
print("Data Type:", sales.dtype)


# Task 2. Calculate the total revenue of the month

sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])

print("\nTASK 2")
print("Total Revenue:", np.sum(sales))


# Task 3. Calculate the average daily sales

print("\nTASK 3")
print("Average Sales:", np.average(sales))


# Task 4. Find the best sales day using argmax

print("\nTASK 4")
best_index = np.argmax(sales)
best_value = sales[best_index]

print("Best Day Index:", best_index)
print("Best Day Number:", best_index + 1)
print("Best Sales Value:", best_value)


# Task 5. Find the worst sales day using argmin

print("\nTASK 5")
worst_index = np.argmin(sales)
worst_value = sales[worst_index]

print("Worst Day Index:", worst_index)
print("Worst Day Number:", worst_index + 1)
print("Worst Sales Value:", worst_value)


# Task 6. Count days with sales above monthly average

sales = np.array([
    120, 150, 180, 90, 200,
    160, 140, 220, 110, 170
])

sales_avg = np.mean(sales)
above_monthly = sales[sales > sales_avg]

print("\nTASK 6")
print("Sales Average:", sales_avg)
print("Above Average Sales:", above_monthly)
print("Number of Days:", len(above_monthly))


# Task 7. Count Slow Days (sales below 20,000)

sales = np.array([
    [10000, 20000, 30000],
    [80000, 10000, 70000]
])

sales_below = sales[sales < 20000]

print("\nTASK 7")
print("Slow Day Sales:", sales_below)
print("Number of Slow Days:", len(sales_below))


# Task 8. Filter sales between 20,000 and 35,000

sales_values = np.array([
    12000, 13000, 14000, 50000,
    40000, 30000, 21000, 25000
])

filtered = sales_values[
    (sales_values > 20000) & (sales_values < 35000)
]

print("\nTASK 8")
print("Filtered Sales:", filtered)


# Task 9. Sales below 10,000 OR above 40,000

sales = np.array([
    10000, 12000, 14000, 35000, 26000, 49000
])

sales_days = sales[
    (sales < 10000) | (sales > 40000)
]

print("\nTASK 9")
print("Selected Sales:", sales_days)
print("Number of Selected Days:", len(sales_days))


# Task 10. Create target labels using np.where()

sales = np.array([
    10000, 20000, 40000, 60000, 50000
])

target_labels = np.where(
    sales >= 30000,
    "Target Achieved",
    "Target Missed"
)

target_count = np.count_nonzero(sales >= 30000)

print("\nTASK 10")
print("Target Labels:", target_labels)
print("Target Achieved Days:", target_count)


# Task 11. Compare first 15 days vs last 15 days

sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])

first_15 = sales[:15]
last_15 = sales[15:]

first_rev = np.sum(first_15)
last_rev = np.sum(last_15)

print("\nTASK 11")
print("First 15 Days Revenue:", first_rev)
print("Last 15 Days Revenue:", last_rev)

if first_rev > last_rev:
    print("First Half Generated More Revenue")
elif last_rev > first_rev:
    print("Last Half Generated More Revenue")
else:
    print("Both Halves Generated Equal Revenue")


# Task 12. Sort sales in descending order and display Top 5 days

sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])

sort_sales = np.sort(sales)[::-1]
top_5_indices = np.argsort(sales)[::-1][:5]

print("\nTASK 12")
print("Descending Sales:", sort_sales)
print("Top 5 Sales:", sales[top_5_indices])
print("Top 5 Day Numbers:", top_5_indices + 1)


# Task 13. Sort sales in ascending order and display Bottom 3 days

sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])

sales_asc = np.sort(sales)
bottom_3_indices = np.argsort(sales)[:3]

print("\nTASK 13")
print("Ascending Sales:", sales_asc)
print("Bottom 3 Sales:", sales[bottom_3_indices])
print("Bottom 3 Day Numbers:", bottom_3_indices + 1)


# Task 14. Add 5% GST using broadcasting

sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])

sales_GST = sales * 1.05

print("\nTASK 14")
print("Original Sales:", sales)
print("Sales Including GST:", sales_GST)


# Task 15. Compare advertisement days and non-advertisement days

sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])

days = np.arange(1, 31)

alternate_sales = sales[0::2]
nonalternate_sales = sales[1::2]

alt_avg = np.mean(alternate_sales)
non_alt_avg = np.mean(nonalternate_sales)

print("\nTASK 15")
print("Advertisement Days:", days[0::2])
print("Non-Advertisement Days:", days[1::2])
print("Advertisement Sales:", alternate_sales)
print("Non-Advertisement Sales:", nonalternate_sales)

print("Advertisement Average:", alt_avg)
print("Non-Advertisement Average:", non_alt_avg)

if alt_avg > non_alt_avg:
    print("Advertisement Days Had Higher Average Sales")
elif non_alt_avg > alt_avg:
    print("Non-Advertisement Days Had Higher Average Sales")
else:
    print("Both Groups Had Equal Average Sales")


# Task 16. Replace sales below 10,000 with exactly 10,000

sales = np.array([
    9000, 20000, 40000, 60000, 50000
])

replace_sales = np.where(
    sales < 10000,
    10000,
    sales
)

original_total = np.sum(sales)
replace_total = np.sum(replace_sales)

print("\nTASK 16")
print("Original Sales:", sales)
print("Replaced Sales:", replace_sales)
print("Original Total:", original_total)
print("New Total:", replace_total)
print("Revenue Difference:", replace_total - original_total)


# Task 17. Reshape the 30-day sales array into a 6x5 matrix

sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])

total_sum = sales.reshape(6, 5)

print("\nTASK 17")
print("Sales Matrix:")
print(total_sum)
print("Total Sales of Each Week:", np.sum(total_sum, axis=1))
print("Total Sales of Each Weekday:", np.sum(total_sum, axis=0))


# Task 18. Find average sales for each weekday column

sales = np.array([
    120, 150, 180, 200, 175, 160, 140, 190, 210, 180,
    170, 160, 200, 220, 190, 175, 185, 195, 210, 230,
    200, 180, 190, 220, 210, 200, 190, 180, 215, 250
])

total_sum = sales.reshape(6, 5)

week_avg = np.average(total_sum, axis=0)

weekday_names = np.array([
    "Weekday 1", "Weekday 2", "Weekday 3",
    "Weekday 4", "Weekday 5"
])

best_day = np.argmax(week_avg)

print("\nTASK 18")
print("Sales Matrix:", total_sum)
print("Weekday Average Sales:", week_avg)
print("Best Performing Weekday:", weekday_names[best_day])
print("Best Weekday Average:", week_avg[best_day])
