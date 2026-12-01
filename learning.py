import numpy as np
a = np.array([10 , 30 ,50])
print(a)

a = np.array([
    [10 , 20 , 30],
    [20 , 40 , 50]
])
print(a)

a = np.array([[
    [10 , 20 , 30],
    [90 , 67 , 45]
]])
print(a)

# Create a 1D array containing 10, 20, 30, 40.
a = np.array([10 , 20 , 30 , 40])
print(a)

# Create a 2D array with 3 rows and 2 columns.
a = np.array([
    [10 , 20 ],
    [20 , 63 ],
    [20 , 56 ]
])
print(a)

# Create a 3D array.
a = np.array([[
    [5 , 5  ,7],
    [5 , 5  ,9],
    [9 , 8  ,0]
]])
print(a.ndim)

print(a.shape)
# Create a 2D array representing 3 students × 4 subjects.
a = np.array([
    [7 , 8 , 8 , 9],
    [9 , 8 , 7 , 8],
    [7 , 4 , 9 , 5]
])
print(a.ndim)

print(a.shape)

print(a.size)

# Find size of (3,4) array.
a = np.array([
    [1 , 5 , 6 , 9],
    [5 , 5 , 6 , 9],
    [5 , 8 , 9  ,7]
])
print(a.size)

# Find size of (2,3,4) array.
a = np.array([[
    [6 , 8 , 9 , 5],
    [7 , 9 , 5 , 3],
    [9 , 8 , 7 , 6],
],
[
    [8 , 9 , 0 , 8],
    [7 , 9 , 5 , 3],
    [9 , 8 , 7 , 6],

]

])
print(a[0::])
print(a.ndim)
print(a.size)
print(a.shape)
print(a[1 , 2  , 3])

# Create an array and print size.
a = np.array([1 , 5 , 8 , 9 , 7])
print(a.size)

print(a.dtype)

print(a[2])

print(a[0 ::])

# First 3 elements print karo.
b = np.array([2 , 4, 5, 3, 6, 2])
print(b[:3:])

# Last 3 elements print karo.
print(b[:-4:-1])

# Every second element print karo.
print(b[0 :: 2])

# Array reverse karo.
print(b[-1::-1])

# 2D array mathi first row print karo.
b = ([
    [2 , 4, 5, 6],
    [6 ,4 , 5 ,6]
])
print(b[0:1:])

a = np.array([1 , 4, 5, 6, 3, 2])
b = a.reshape(2,3)
print(b)

# (12,) array ne (3,4) ma reshape karo.
a = np.array([2 , 4, 3, 5, 6, 4, 7, 2, 8, 9, 11, 4])
b = a.reshape(3,4)
print(b)

# 12 elements ne (2,6) ma reshape karo.
a = np.array([2 , 4, 3, 5, 6, 4, 7, 2, 8, 9, 11, 4])
b = a.reshape(2,6)
print(b)

# 24 elements ne (2,3,4) ma reshape karo.
a = np.array([2 , 4, 3, 5, 6, 4, 7, 2, 8, 9, 11, 4 , 2 , 6 ,6 ,6, 4, 3, 4, 2, 4, 2, 1, 5])
b = a.reshape(2,3,4)
print(b)

a = np.array([
    [4 , 6 , 7 ,8],
    [9 , 8 , 7 ,6],
    [5 , 4 ,3 , 1]
])
b = (a.flatten())
print(b)

# 2D array flatten karo.
a = np.array([
    [2 , 3, 4],
    [4 , 5, 3],
    [3 ,2 , 1]
])
b = (a.flatten())
print(b)

# 3D array flatten karo.
a = np.array([[
    [2 , 3, 4],
    [6 ,4 ,3],
    [6 , 4, 3],

]])
print(a.ndim)
b = (a.flatten())
print(b)

a = np.array([[1,2], [3,4] , [7, 5] , [9 ,5]])

print(a.ravel())

# 10 questions in end to flatten :=
# Create a 3D NumPy array with shape (2, 3, 4) and print its ndim, shape, size, and dtype.

a = np.array ([[
    [3 , 4, 5 , 6],
    [4 , 6, 2,  7],
    [6 , 5, 4 , 6],

    [4 ,5 ,6 ,3],
    [5 ,4 ,3 ,2],
    [5 ,6 ,4 ,3]
]])
print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)

# Create the array:
[10, 20, 30, 40, 50, 60, 70, 80]

# Print the first 4 elements, last 3 elements, and reverse the array using slicing.
a = np.array([10, 20, 30, 40, 50, 60, 70, 80])
print(a[:4])
print(a[-1:-4:-1])
print(a[-1::-1])

# Create a 3 × 4 array containing numbers from 1 to 12. Using indexing, print the element at row 2, column 3.
a = np.array([
    [1 , 2, 3, 4],
    [5 ,6 ,7 ,8],
    [9 ,10 , 11, 12]

])
print(a[2,3])

# Create an array containing numbers from 1 to 12 and reshape it into a 2 × 6 array. Then reshape the same array into a 3 × 4 array.
a = np.array([1 ,3, 2, 5, 6 , 5, 3, 4, 6 ,8 ,12 ,3])
b = (a.reshape(2,6),(3,4))
c= (a.reshape(3,4))
print(b)
print(c)

# Create a 2 × 3 array and print:
a = np.array([
    [3 ,4 ,5],
    [5 ,4 ,6]
])
# first row
print(a[0])

# second row
print(a[1])

# first column
print(a[:,0])

# last column
print(a[:,-1])

# Create two NumPy arrays:
a = [10, 20, 30, 40]
b = [5, 10, 15, 20]

# Perform addition, subtraction, multiplication, and division between them.


a = np.array([10, 20, 30, 40])
b = np.array([5, 10, 15, 20])

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# Add 5 to every element.
a = np.array([2 , 5, 4, 5, 3])
b = a + 5
print(b)

# Subtract 5 from every element.
a = np.array([2 , 5, 4, 5, 3])
b = a - 5
print(b)

# Multiply every element by 2.
a = np.array([2 , 5, 4, 5, 3])
b = a * 2
print(b)

# Divide every element by 10.
a = np.array([2 , 5, 4, 5, 3])
b = a % 10
print(b)

#ravel 
a = np.array([
[
    [3 ,4],
    [4 ,5]
],
[
    [8, 5],
    [4 ,5]
] 
])

print(a.ravel())

# 2D array par ravel() use karo.
a = np.array([[
[
    [4 ,5],
    [5 ,6]
],
[
    [4 ,5],
    [6 ,5]
]
]])
print(a.flatten())
print(a.ravel())

# flatten() ane ravel() na difference lakho.
print(a.flatten())
print(a.ravel())

a = np.array([5 ,4 ,3, 6,2])

b = a.copy()

a[2] = 100

print(b)
print(a)

b = a.view()

b[1] = 200
print(a)
print(b)

# Copy banavi original change thay chhe ke nahi check karo.
a = np.array([5 ,4 ,3 ,6, 3,2])

b = a.view()
b[0] = 50
# print(b)
print(a)

# 12. Concatenation

a = np.array([2 ,3 ,4 ,5])
b = np.array([2 ,1 ,4 ,2])

# print(a.ndim)
c = np.concatenate((a,b))
print(c)

# Two arrays concatenate karo.
a = np.array([6 ,4])
b = np.array([4 ,3])
c = np.concatenate((a ,b))
print(c)

# 2D arrays concatenate karo.
a = np.array([
    [4 ,3],
    [6 ,4]
])
b = np.array([
    [5 ,4],
    [3 ,4]
])
c = np.concatenate((a ,b))
print(c)

print(a.ndim)

# split
a = np.array([5 ,4 ,3 ,2 , 5, 4])
print(np.split(a,3))

# 6 elements ne 2 parts ma split karo.
a = np.array([6 ,5 ,4 ,3 ,2 ,1])
print(np.split(a,2))

# 12 elements ne 4 parts ma split karo.
a = np.array([5 ,4 ,3 ,2 ,3,2,3,5,6,7,8,9])
print(np.split(a,4))

# 2D array split karo.
a = np.array([
    [3 ,4],
    [6 ,5]
])
# print(a.flatten())

# hstack() and vstack()
a = np.array([3 ,4 ,5 ,5,3,2,1])
b = np.array([5 ,4 ,3 ,2 ,4, 2, 1])
c = np.hstack((a , b))
print(c)

d = np.vstack((a , b))
print(d)

a = np.array([10,20,40,39,30])
print(np.where(a > 20))

print(np.sort(a))

# Sort marks.
a = np.array([30,20,18,56,45])
print(np.sort(a))

# Sort array in ascending order.
print(np.sort(a))

# Sort a 2D array.
a = np.array([
[10 ,5 ],
[6 ,7]
])
print(np.sort(a))

# Find highest value after sorting.
print(np.sort(a)[-1])

# filtering
a = np.array([60,46,57,35])
print(a[a > 10])

# Marks > 50 filter karo.
a = np.array([60,57,45,61,30])
print(a[a > 50])

# Even numbers filter karo.
print(a[a % 2 == 0])

# Salary > 50000 filter karo.
salary = np.array([10000,50000,40000,60000])
print(salary[salary  > 50000])

a = np.array([4,3,2,2,1,4,5])
print(np.unique(a))

# Duplicate marks remove karo.

# Unique ages find karo.
ages = np.array([10 , 30 , 45 , 30 ,  17 , 35])
print(np.unique(a))

# Unique categories find karo.
cate = np.array([40,39,12,45,60,60,50])
print(np.unique(cate))

# Insert, Append, Delete
a = np.array([10,30,45,60])
print(np.append(a , 40))
print(np.insert(a , 1 , 70))
print(np.delete(a , 1))

# End ma 50 add karo.
print(np.append(a , 50))

# Index 2 par 100 insert karo.
print(np.insert(a , 2 , 100))

# # Index 1 delete karo.
print(np.delete(a , 1))

a = np.array([2 ,3 ,1 ,4 ,5])
for x in a:
    print(x)

# Array na badha elements print karo.
a = np.array([1 ,2 ,3,4 ,5,1 ,5])
for x in a:
    print(x)

# 2D array ni each row print karo.
a = np.array([
    [3 ,2],
    [4 ,3]
])
for x in a:
    print(x * 2)

# Each element × 2 print karo.

# Only Questions — No Answers

# Create a 1D NumPy array containing numbers from 10 to 50 and print its ndim, shape, size, and dtype.
a = np.array([10 , 20 ,30 ,40 ,50])
print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)

# Create a 2D array with 3 rows and 4 columns using numbers from 1 to 12. Print its shape and size.
a = np.array([
    [1 ,2,3 ,4],
    [5 ,6 ,7 ,8],
    [8 ,9,11,12]
])
print(a.size)
print(a.shape)

# Create a 3D array with shape (2, 3, 4) and print its ndim and shape.
a = np.array([[
    [2 ,3 ,4],
    [4 ,5 ,6],
    [6 ,8,7]
]])
print(a.ndim)
print(a.shape)

# Given:

a = np.array([10, 30, 20, 40, 50, 70])

# Print the first element, third element, and last element using indexing.
print(np.sort(a))
print(a[0])
print(a[3])
print(a[-1])

# Given:
a = np.array([10, 20, 30, 40, 50, 60, 70, 80])

# Using slicing, print:

# first 4 elements
print(a[:4])
# last 3 elements
print(a[-3:])

# elements from index 2 to 6
print(a[2:7])

# reverse array

# Create this 2D array:
a = np.array([

    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# Print the first row, last row, first column, and last column.
print(a[0])
print(a[1])
print(a[: ,0])
print(a[: ,-1])

# Create an array containing numbers from 1 to 12 and reshape it into a 3 × 4 array.
a = np.array([
    [1 ,2 ,3 , 10],
    [4 ,5 ,6 , 11],
    [7 ,8 ,9 , 12]
])
print(a)

# Create an array containing numbers from 1 to 24 and reshape it into a 2 × 3 × 4 array.
a = np.array([
[
    [1 ,2 ,3 ,4],
    [5 ,6,7 ,8],
    [9 ,10 ,11,12]
],
[
    [13 , 14 ,15 ,16],
    [17 , 18 , 19 , 20],
    [21 , 22 ,23 , 24]
]
])
print(a.ndim)
print(a)

# Create a 2 × 3 array and print its first row and second column using indexing.
a = np.array([
    [2 ,3 ,4],
    [5 ,6 ,7]
])
print(a[0])
print(a[:, 2])

# Given:
a = np.array([10, 20, 30, 40])
b = np.array([2, 4, 5, 8])

# Perform addition, subtraction, multiplication, and division.
print(a + b)
print(a - b)
print(a * b)
print(a / b)

# Given:
a = np.array([10, 20, 30, 40, 50])

# Add 5, subtract 2, multiply by 3, and divide by 5.
print(a + 5)
print(a - 2)
print(a * 3)
print(a // 5)

# Given:
a = np.array([10, 25, 40, 55, 70, 85, 100])

# Using filtering, find:

# values greater than 50
print(a[a > 50])

# values less than 50
print(a[a <50])

# even values
print(a[a % 2 == 0])

# Create a marks array containing 8 students' marks. Filter and display students having marks greater than or equal to 50.
# Create:
a = np.array([50, 10, 80, 30, 60, 20, 90 , 100])
print(a[a >= 50])

# Sort the array in ascending order and find the maximum and minimum values.
print(np.sort(a))
print(a[0])
print(a[-1])

# Create an array containing duplicate values. Use np.unique() to find only the unique values.
a = np.array([10 ,2 ,40,30,24,12,12,34, 12])
print(np.unique(a))

# Create an array from 1 to 10. Use np.where() to find the positions of numbers greater than 5.
a = np.array([1 ,2 ,3 ,4 ,5 ,6 ,7 ,8,9,10])
print(np.where(a > 6))

# Create two arrays and join them using np.concatenate().
a = np.array([4 ,3, 2,5 ,6 ,1])
b = np.array([8 ,7,6,4,2,6])
c = np.concatenate((a , b))
print(c)

# Create an array from 1 to 12 and split it into 3 equal parts using np.split().
a = np.array([1 ,2 ,3 ,4 , 5,6 ,7 ,8 ,9,10,11,12])
print(np.split(a , 3))

# Create two 2D arrays and combine them using both np.hstack() and np.vstack().
a = np.array([
    [3 ,4 ,5],
    [5 , 6, 7]
])
print(np.hstack(a))
print(np.vstack(a))

# 🔥 Final Mixed Question: Create a 3 × 4 array → print its ndim, shape, and size → access one element using indexing → slice the first two rows → filter values greater than 5 → reshape it into (2, 6) → finally convert it into a 1D array using flatten().
a = np.array([
    [2 ,3,4,5],
    [6,4,5,7],
    [3 ,2,1,5]
])
print(a.ndim)
print(a.shape)
print(a.size)
print(a[0])
print(a[0],a[1])
print(a[a > 5])
print(a.reshape(2 , 6))
print(a.flatten())

# 22. Aggregation Functions ⭐⭐⭐
a = np.array([3 ,2 ,4 ,5 ,6 ,10])
print(np.sum(a))
print(np.min(a))
print(np.max(a))
print(np.mean(a))
print(np.std(a))
print(np.var(a))

a = np.array([
    [9 , 8 ,7],
    [6 , 4 , 2],
    [8 , 9 , 1]
])
print(np.sum(a , axis=0))
print(np.sum(a , axis=1))

# Column-wise sum find karo.
a = np.array([
    [9 , 1 ,7],
    [6 , 8 , 2],
    [8 , 11 , 1]
])
print(np.sum(a , axis = 1))

# Row-wise sum find karo.
print(np.sum(a , axis = 0))

# Column-wise mean find karo.
print(np.mean(a , axis=1))

# Row-wise maximum find karo.
print(np.max(a , axis=1))

# [10,20,30] + 5
a = np.array([1 ,2 ,3 ,4 ,10 ,22, 12])
print(a + 5)

# 2D array + 1D array.
a = np.array([
    [6 , 9],
    [9 ,7]
])
b = np.array([9 , 7 , 8 ,6 , 5])
c = np.concatenate((a.ravel(),b))
print(c)

a = np.array([5 ,4 ,3 ,6 ,1 ,7])
b = np.random.rand(6)
print(b)

c = np.random.randint(1.7 , 10.5 , 6)
print(c)

# Maximum marks no index find karo.
marks = np.array([31 , 30 ,67 , 80 , 57 , 81])
print(np.argmax(marks))

# Minimum marks no index find karo.
print(np.argmin(marks))

# Highest salary vala index find karo.
print(np.argmax(marks))

# 27. cumsum()
a = np.array([30 , 40 , 50 ,60])
print(np.cumsum(a))


# [5,10,15,20] par cumsum.
a = np.array([5,10,15,20])
print(np.cumsum(a))

# Explain real-world use.
salary = np.array([90000,70000,76000,54000])
print(np.cumsum(salary))

# 28. diff() and sign()
a = np.array([20,-50,36,90,0,0])
print(np.diff(a))

print(np.sign(a))

# 29. nonzero()
print(np.count_nonzero(a))

# print(np.select_nonzero(a))


# Every number square karo.
b = np.array([1 ,2 ,4 ,5 ,6])
print(b * 2)

# Every number cube karo.
b = np.array([1 ,2 ,4 ,5 ,6])
print(b * 3)

# Every value ×100 karo.
b = np.array([1 ,2 ,4 ,5 ,6])
print(b * 100)

# Every value ma 10 add karo.
b = np.array([1 ,2 ,4 ,5 ,6])
print(b + 10)

# Level 1 — Basic

# Create a NumPy array containing numbers from 1 to 10 and print its ndim, shape, size, and dtype.
a = np.array([3 ,4 ,5 ,2 ,6 ,7 ])
print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)

# Create a 2 × 4 array using NumPy and print its ndim and shape.
a = np.array([
    [2 ,3,4 , 5],
    [6 ,7 ,8 , 6],
    [5 ,6 ,7,8]
])
print(a.ndim)
print(a.shape)

# Create a 3D array with shape (2, 3, 4) and print its ndim and size.
a = np.array([[
    [3 ,4 ,5],
    [6 ,7 ,8],
    [7,8,9]
],
[
    [3 ,4 ,5],
    [6 ,5 ,4],
    [6 ,5 ,4]
]
])
print(a.ndim)
print(a.shape)

# Create a NumPy array containing the marks:
# 75, 82, 91, 68, 55, 89

# Print the array and its dtype.
a = np.array([6 ,5 ,4 ,3, 2])
print(a.dtype)

# Create a 3 × 3 array containing numbers from 1 to 9 and print its shape and size.
a = np.array([3 ,4 ,5 ,2 ,1])
print(a.shape)
print(a.size)

# 🟢 Level 2 — Indexing & Slicing
# Given:
a = np.array([10, 20, 30, 40, 50, 60])

# Print the first, third, and last elements using indexing.
print(a[0])
print(a[3])
print(a[-1])

# Given:
a = np.array([10, 20, 30, 40, 50, 60, 70, 80])

# Print:

# first 4 elements
print(a[0:4])

# last 3 elements
print(a[-3:])

# elements from index 2 to 6
print(a[2 : 7])

# reverse array
# Create this array:
a = np.array (
 [[10, 20, 30],
 [40, 50, 60],
 [70, 80, 90]
 ])

# Print 50, 70, and 30 using indexing.
print(a[2 , 0])
print(a[1 , 1])
print(a[0 , 2])

# Using the same 2D array, print the first row, last row, first column, and last column.
print(a[0])
print(a[2])
print(a[:,0])
print(a[:,-1])

# 🟡 Level 3 — Reshape

# Create an array from 1 to 12 and reshape it into (3, 4).
a = np.array([5 ,5, 8,6,5,4,3,7,8,9,5,4])
print(a.reshape(3 ,4))

# Create a 4 × 6 array and reshape it into 6 × 4.
a = np.array([
    [2 ,4,5,3,2,1],
    [5 ,4,2,6,3,6],
    [4 ,4,5,6,3,2],
    [7 ,6,5,4,3,2]
])
print(a.reshape(6 ,4))

# 🟡 Level 4 — Arithmetic
# Given:
a = np.array([10, 20, 30, 40, 50])

# Add 10 to every element.
print(a + 10)

# Using the same array, multiply every element by 2, then divide every element by 5.
print(a * 2)
print(a // 5)

# Given:
a = np.array([10, 20, 30, 40])
b = np.array([2, 4, 5, 8])

# Perform:

# addition
print(a + b)

# subtraction
print(a - b)

# multiplication
print(a * b)

# division
print(a // b)

# 🟠 Level 5 — Filtering & Searching
# Given:
a = np.array([10, 25, 40, 55, 70, 85, 100])

# Using filtering, find values:

# greater than 50
print(a[a > 50])

# less than 50
print(a[a < 50])

# greater than or equal to 70
print(a[a > 70])

# Create an array containing 10 student marks and filter students who scored 60 or more.
# print(a[a > 10 and a < 60])
# Given:
a = np.array([11, 20, 33, 42, 55, 68, 71, 80])

# Find all even numbers using NumPy filtering.
print(a[a % 2 == 0])

# Create an array and use np.where() to find the positions of values greater than 50.
print(np.where(a > 50))

# Create an array containing duplicate numbers and use np.unique() to find the unique values.
a = np.array([7 ,7,6,5,4,3,2,1,3])
print(np.unique(a))

# 🟠 Level 6 — Sorting & Combining
# Given:
a = np.array([50, 10, 80, 30, 60, 20, 90])

# Sort the array in ascending order and find the maximum and minimum values.
print(np.sort(a))
print(np.max(a))
print(np.min(a))

# Create two 1D arrays and join them using np.concatenate().
a = np.array([5 ,5,6,4,4,3,2])
b = np.array([4 ,3,2,1,5,2])
c = np.concatenate((a , b))
print(c)

# Create an array from 1 to 12 and split it into 3 equal parts using np.split().
a = np.array([4 ,5,4,5,3,2,1,6,5,4,3,2])
print(np.split(a , 3))

# Create two 2D arrays with the same number of columns and combine them using np.vstack(). Then create two 2D arrays with the same number of rows and combine them using np.hstack().
a = np.array([
    [4 ,5 ,6],
    [7,8,5],
    [7,6,5]
])
print(np.hstack(a))
print(np.vstack(a))

# 🔥 30. Final Mixed Challenge

# Create this array:

a = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])

# Perform all of these:

# Print ndim
print(a.ndim)

# Print shape
print(a.shape)

# Print size
print(a.size)

# Print dtype
print(a.dtype)

# Print the element 70
print(a[1 , 2])

# Print the first row
print(a[0])

# Print the last column
print(a[:,-1])

# Slice the first two rows
print(a[1])

# Find values greater than 60
print(a[a > 50])

# Add 5 to every element
print(a + 5)

# Reshape it into (2, 6)
print(a.reshape(2 , 6))

# Finally convert the original array into a 1D array using flatten().
print(a.flatten())


a = np.array([10 , np.inf , 60])
print(a)

b = np.array([20 , -np.inf , 90])
print(b)

# Array ma np.inf add karo.
a = np.array([10, np.inf ,30])
print(a)

# np.isinf() use kari infinity check karo.
a = np.array([10 , np.isinf , 80])
print(a)

# Positive and negative infinity identify karo.
a = np.array([10 , np.inf , 90])
print(a)

a = np.array([20 , 40 ,30 ,40 ,50])
print(np.percentile(a , 50))

a = np.array([8 ,6 ,4,3,2])
print(np.percentile(a , 4))


a = np.array([6 ,7 ,5])
b = np.array([6 ,5,4])
print(np.concatenate((a , b)))

# Three arrays concatenate.
a = np.array([6 ,7 ,5])
b = np.array([6 ,5,4])
c = np.array([6 ,5,4])
print(np.concatenate((a , b ,c)))

# 2D arrays axis=0 par concatenate.
a = np.array([
    [6 ,7,5],
    [8 ,7,6]
])
b = np.array([
    [4 ,5,6],
    [6 ,5,4]
])
c = np.concatenate((a , b), axis = 0)
print(c)

# 2D arrays axis=1 par concatenate.
a = np.array([
    [5 ,6,4],
    [8 ,7,6]
])
b = np.array([
    [6 ,7,5],
    [6 ,5,4]
])
c = np.concatenate((a ,b),axis = 1)

a = np.array([7 ,6,5,4,3])
print(np.clip(a , 2 , 7))

b = np.array([6 ,5,4])
print(np.clip(a , 2 , 5))

# 35. average()

a = np.array([7,6,4,3,10,12,16])
print([np.average(a)])

# Student marks average.
print([np.average(a)])

# Product prices average.
a = np.array([7 ,6,5,4,8,3,2])
print(np.average(a))

# Weighted average calculate karo.
a = np.array([60 ,50,40,70,86])
print(np.average(a))

# 36. linspace()

# 0–100 vachche 10 equally spaced numbers.
a = np.array([5 ,6,4,7,3,2,1])
print(np.linspace(0 , 10 , 5))

# 1–10 vachche 5 values.
a = np.array([4 ,3,2,5,1,6])
print(np.linspace(a , 10 ,5))


# arange() ane linspace() difference explain karo.
a = np.array([6 ,5,4,3,2,8])
print(np.linspace(a , 10 , 6))

# 37. zeros()
print(np.zeros((3 , 4)))

# 3 × 3 zeros array.
# 2 × 5 zeros array.
print(np.zeros((2 , 5)))

# 3D zeros array.
print(np.zeros((2 , 3, 4)))

# 8. ones()
print(np.ones((3 , 3)))

# Index [0,2,4] values select karo.
a = np.array([4 ,3,5,3,2,1])
index = [0 , 2, 4]
print(a[index])

# Multiple rows select karo.
a = np.array([
    [4 ,5 ,6],
    [8,6,5],
    [9,7,6]
])
print(a[1 : 4])

# Specific columns select karo.
print(a[:,1])

# 🔥 NumPy Full Mixed Practice — 30 Questions

# Only Questions — No Answers

# Create a NumPy array from 1 to 20. Print its ndim, shape, size, and dtype.
a = np.array([1 ,2,3,4,5,6,7,8,9,10])
print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)

# Create a 3 × 4 array from 1 to 12. Print the element at row 2, column 4.
a = np.array([
    [5 ,4,6,7],
    [7,5,4,6],
    [8,7,6,9]
])
print(a[2,:])
print(a[:,2])

# Create an array:
a = np.array([15, 25, 35, 45, 55, 65, 75, 85])

# Print the elements from index 2 to 6.
print(a[2 : 6])

# Create a 2 × 3 × 4 array using numbers from 1 to 24. Print its shape and size.
a = np.array([[
[
    [1 ,2,3,4],
    [5 ,6,7,8],
    [9 ,10 ,11,12]
],
[
    [13,14,15,16],
    [17,18,19,20],
    [21,22,23,24]
]
]])
print(a.ndim)
print(a.size)

# Create a 2D array and print its first row, last row, first column, and last column.
a = np.array([
    [4 ,5 ,6],
    [7 ,6,5],
    [7,6,5]
])
print(a[1:,])

# Create an array from 1 to 10 and use np.where() to find the positions of numbers greater than 5.
a = np.array([i for i in range(1 , 10)])
print(np.where(a >=5))

# Create a 3 × 4 marks array and calculate the row-wise sum and column-wise sum using axis.
a = np.array([
    [8 , 9 ,6],
    [0 , 8 ,7],
    [8 , 6 ,5]
])
print(np.sum( a , axis = 0))

# Create a 3 × 4 array and calculate the row-wise average.
a = np.array([
    [5 ,4,6,3],
    [7 ,6,5,3],
    [8 ,7,6,5]
])
print(np.sum(a , axis = 1))

# Create an array of 10 random integers between 1 and 100. Find its maximum, minimum, mean, and standard deviation.
a = np.random.randint(1 , 100 , 10)
print(np.max(a))
print(np.min(a))
print(np.mean(a))
print(np.std(a))

# Given:
a = np.array([10, 20, 30, 40, 50])

# Find its 25th, 50th, and 75th percentile.
print(np.percentile(a , 25))
print(np.percentile(a , 50))
print(np.percentile(a , 75))

# Create:
a = np.array([10, 20, 30, 40, 50])

# Use np.cumsum() and np.diff() and observe the results.
print(np.cumsum(a))
print(np.diff(a))

# Create:
a = np.array([0, 10, 0, 20, 0, 30])

# Find the positions of all non-zero elements.
# a = np.array([2 ,3,4,2,1,5,6,7])
print(np.nonzero(a))

# Create:

a = np.array([-10, -5, 0, 5, 10])

# Find the sign of every value using np.sign().
print(np.sign(a))

# Create an array:
a = np.array([5, 15, 25, 35, 45, 55])

# Use np.clip() to keep all values between 20 and 40.
print(np.clip(a , 20 , 40))

# Create an array using np.linspace() containing 10 equally spaced values between 0 and 100.
a = np.array([4,3,5,2,6,7,8,9])
print(np.linspace(0 , 100 , 10))

# Create a 3 × 4 zeros array and a 2 × 5 ones array. Print their shape and size.

a = np.zeros((3 , 4))
print(a)

b = np.ones((2 , 5))
print(b)

# Create a 2D array and use fancy indexing to select specific rows and specific columns.
a = np.array([
    [7 ,6,5,4],
    [7,6,5,8],
    [8,7,3,2]
])
print(a[0 : 2])

# 🔥 Full Mixed Challenge

# Create a student dataset with 5 students × 4 subjects using NumPy and perform all of these operations:
a = np.array([6 ,5,4,7,3,8])

# Print ndim
print(a.ndim)
# Print shape

print(a.shape)

# Print size
print(a.size)

# Print dtype
print(a.dtype)

# Select one student's marks using indexing
a = np.array([6 ,5,4,7,3,8])
print(a[2])

# Select first two students using slicing
a = np.array([6 ,5,4,3,6])
print(a[0:3])

# Select one subject/column
a = np.array([
    [4 ,5,6],
    [6 ,5,7],
    [8,9,7]
])
print(a[:,1])

# Calculate subject-wise average using axis
print(np.average(a , axis = 0))

# Calculate student-wise average using axis
print(np.average(a , axis = 1))

# Find students with average marks greater than 70
a = np.array([4 ,5,3,6,7,2,9,8,0,0,3])
print(np.average(a[a > 7]))

# Find maximum marks
print(np.max(a[a > 7]))

# Find minimum marks
print(np.min(a[a > 7]))

# Find the index of the highest marks using argmax()
print(np.argmax(a))

# Sort the marks
print(np.sort(a))

# Find unique marks
print(np.unique(a))

# Calculate percentile
a = np.array([7 ,6,8,5,4,5,3,2,3])
print(np.percentile(a , 50))

# Add 5 to every mark using broadcasting
print(a + 5)

# Flatten the complete dataset into a 1D array
a = np.array([
    [7 ,6,5],
    [6 ,7,8],
    [9 ,8,7]
])
print(a.flatten())

num = np.array([10 , 30 , 40])
print(num)

num = np.array([10.6 , 30.9 ,29 , 80])
print(num)

fruits = np.array(["mango" , "orange" , "banana"])
print(fruits)

bool = np.array([True , False])
print(bool)

mix = np.array([10.5 , 10, "mango"])
print(mix)

# 1 - d array
num = np.array([10 , 23 , 52 , 91])
print(num)

# 3 - d array
num = np.array([
    [[1 , 5 , 9],
     [4 , 6 , 8],
     [8 , 9 , 0]
    ],
     [[2 , 4 ,5 ],
      [4 , 5, 7],
      [6 , 7 , 9]]
     ])
print(num)
print(num[0 , 0 , 2])
print(num[1 ,1 , 2])

print(num.ndim)
print(num.shape)
print(num.size)
# print(num.dtype)

# # Your practice
# # 0/6 completed

# # Create a 1D NumPy array containing the numbers 10, 20, 30, 40, and 50.
num = np.array([10 ,20 , 30 , 40 , 50])
print(num)

# # Create a 2D NumPy array containing marks of 3 students in 2 subjects.
num = np.array([
    [1 , 4],
    [4 , 6],
    [7 , 8]
])
print(num)

print(num.ndim)
print(num.shape)
print(num.size)
print(num.dtype)


# # Create a 3D NumPy array with 2 layers, 2 rows, and 3 columns.
num = np.array([
    [[2,4],
     [6 ,5],
     [6 ,7]],

     [[4 , 6],
      [6 , 7],
      [8 , 9]]
])
print(num.ndim)
print(num [1 , 1 , 1])

# # Print the first and last elements of a 1D array.
num = ([ 1, 4 , 5, 6])
print(num[0])
print(num[-1])

# Access the value in the second row and third column of a 2D array.
num = np.array([
    [2 , 4, 5],
    [4 , 6, 7],
    [9 , 7, 5]
])
print(num[2 , 2])

# Print the ndim, shape, and size of a NumPy array.
print(num.ndim)
print(num.shape)
print(num.size)


# Create a 1D array containing 10, 20, 30, 40.

a = np.array[(10 , 20 , 30 , 40 ,50)]
print(a)


