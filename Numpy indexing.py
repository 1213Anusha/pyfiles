#Numpy Indexing::
#prgm1
import numpy as np
'''arr = np.array([10, 20, 30, 40, 50])
print(arr)'''

#prgm2
'''arr = np.array([10, 20, 30, 40, 50])
print(arr[0])
print(arr[4])'''

#prgm3 Negative Indexing
'''arr = np.array([10, 20, 30, 40, 50])
print(arr[-1])
print(arr[-2])'''

#prgm Slice elements
'''arr = np.array([10, 20, 30, 40, 50])
print(arr[1:4])'''

#prgm5 slice from start
'''arr = np.array([10, 20, 30, 40, 50])
print(arr[:3])'''

#prgm6 slice till End
'''arr = np.array([10, 20, 30, 40, 50])
print(arr[2:])'''

#prgm7 slice with step
'''arr = np.array([10, 20, 30, 40, 50])
print(arr[::2])'''

#prgm8 Reverse Array
'''arr = np.array([10, 20, 30, 40, 50])
print(arr[::-1])'''

#prgm9 Modify element using Index
'''arr = np.array([10, 20, 30, 40, 50])
arr[2] = 99
print(arr)'''

#prgm10 Modify slice
'''arr = np.array([10, 20, 30, 40, 50])
arr[1:3] = [77, 88]
print(arr)'''

#prgm11 Boolean Indexing
'''arr = np.array([10, 20, 30, 40, 50])
print(arr[arr > 30])'''

#prgm12 multiple Conditions
'''arr = np.array([10, 20, 30, 40, 50])
print(arr[(arr > 20) & (arr < 80)])'''

#prgm13 Fancy Indexing
'''arr = np.array([10, 20, 30, 40, 50])
print(arr[[0, 2, 4]])'''

#prgm14 Index using np.where
'''arr = np.array([10, 20, 30, 40, 50])
indices = np.where(arr > 50)
print(indices)
print(arr[indices])'''

#prgm15 Indexing with List
'''arr = np.array([10, 20, 30, 40, 50])
idx = [1, 3]
print(arr[idx])'''

#part - 2 2D Array indexing (programs 16-35)
#prgm16 
'''arr2d = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])
print(arr2d)'''

#prgm17 Acess element (Row, Column)
'''arr2d = np.array([[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]])
print(arr2d[0, 1])'''

#prgm18 Access using separate Indices
'''arr2d = np.array([[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]])
print(arr2d[2][1])'''

#prgm19 Access Entire Row
'''arr2d = np.array([[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]])
print(arr2d[1])'''