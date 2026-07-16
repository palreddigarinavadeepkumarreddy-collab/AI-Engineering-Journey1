"""
===========================================
NumPy Arrays
===========================================

Author : Navadeep Kumar Reddy
Topic  : Array Creation in NumPy

What is an ndarray?
-------------------
A NumPy ndarray (N-dimensional array) is a homogeneous
collection of elements stored in contiguous memory.

Why use ndarray instead of Python lists?
----------------------------------------
1. Faster computations
2. Less memory usage
3. Vectorized operations
4. Better cache locality
5. Efficient numerical computing

Real World Applications
-----------------------
- Machine Learning datasets
- Images
- Audio Signals
- Time Series
- Scientific Computing
- Computer Vision
"""

import numpy as np
print("========== Creating Arrays ==========\n")
arr1 = np.array([1,2,3,4,5])
print(arr1)
print(type(arr1))
# np.array()
#
# Converts Python lists (or tuples)
# into NumPy ndarray.
print("\n========== 2D Arrays ==========\n")

matrix = np.array([
    [1,2,3],
    [4,5,6]
])

print(matrix)
print("\n========== Zeros ==========\n")

zeros = np.zeros((3,4))

print(zeros)
# Creates an array filled with zeros.
#
# Shape:
# (rows, columns)
print("\n========== Ones ==========\n")

ones = np.ones((2,5))

print(ones)
print("\n========== Full ==========\n")

full = np.full((3,3),7)

print(full)
# Every element is initialized
# with the given value.
print("\n========== Identity ==========\n")

identity = np.eye(4)

print(identity)
# Creates an Identity Matrix.

# Main diagonal = 1

# Others = 0
print("\n========== arange ==========\n")

numbers = np.arange(1,21,2)

print(numbers)
# Syntax

# np.arange(start,stop,step)
print("\n========== linspace ==========\n")

values = np.linspace(0,1,5)

print(values)
# Creates equally spaced numbers.

# Unlike arange()

# linspace() specifies

# Number of values

# instead of step size.
arr = np.array([1,2,3],dtype=np.float64)

print(arr)

print(arr.dtype)
print("\n========== Shape ==========\n")

matrix = np.array([
    [1,2,3],
    [4,5,6]
])

print(matrix.shape)
print("\n========== Dimensions ==========\n")

print(matrix.ndim)
print("\n========== Size ==========\n")

print(matrix.size)
print("\n========== Memory ==========\n")

print(matrix.itemsize)

print(matrix.nbytes)
"""
===========================================
Practice Questions
===========================================
"""
#1. Create a 5x5 matrix of zeros.
zeros1 = np.zeros((5,5))
#2. Create a 3x4 matrix filled with 99.
matrix1 = np.full((3,4),99)
#3. Create numbers from 10 to 100.
matrix2 = np.arange(10,101)
#4. Create 20 equally spaced values.
values1 = np.linspace(0,1,20)
#5. Create an identity matrix of size 6.
identity1 = np.eye(6)
#6. Create a float array.
arr2 = np.array([1,2,3],dtype = np.float64)
#7. Print shape, ndim,
#   size, itemsize and nbytes.
print(zeros1.shape)
print(zeros1.ndim)
print(zeros1.size)
print(zeros1.itemsize)
print(zeros1.nbytes)
"""
===========================================
Interview Questions
===========================================

1. Why is NumPy faster than Python Lists?
numpy is faster than python because it is implemented in c and it is optimised for numerical computations. It is also more memory efficient than python lists. It is also vectorized which means the operations are performed on the whole array rather than element by element. It also has better cache locality which means the data is stored in contiguous memory locations which makes it faster to access.
2. What is an ndarray?
ndarray is a homogeneous collection of elements stored in contiguos memory. It is the core data structure of numpy. It can be of any dimension and can hold any data type. It is also more memory efficient than python lists.
3. Difference between arange() and linspace()?
arange() creates an array of evenly spaced values within a given interval. It takes three arguments: start, stop and step. It returns an array of values starting from start to stop with a step size of step. linspace() creates an array of evenly spaced values over a specified interval. It takes three arguments: start, stop and num. It returns an array of num evenly spaced values starting from start to stop.
4. Difference between zeros(), ones() and full()?
zeros() creates an array filled with zeros. It takes a shape as an argument and returns an array of the given shape filled with zeros. ones() creates an array filled with ones. It takes a shape as an argument and returns an array of the given shape filled with ones. full() creates an array filled with a specified value. It takes a shape and a value as arguments and returns an array of the given shape filled with the specified value.
5. What does dtype mean?
dtype stands for data type. It is an attribute of the ndarray that specifies the type of elements in the array. It can be any valid numpy data type such as int, float, complex, bool, etc. It can also be specified while creating the array using the dtype argument.
6. Difference between shape and size?
shape returns a tuple containing the dimensions of the array. size returns the total number of elements in the array.
7. What does itemsize represent?
itemsize represents the size in bytes of each element in the array. It is an attribute of the ndarray that can be accessed using the itemsize property. It is useful for understanding the memory usage of the array.
8. What is nbytes?
nbytes represents the total size in bytes of the array. It is an attribute of the ndarray that can be accessed using the nbytes property. It is useful for understanding the overall memory usage of the array.
"""
