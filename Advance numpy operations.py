#Advance Numpy operations:
#Broadcasting::
#prgm1
'''import numpy as np
array1 = np.array([1, 2, 3])
array2 = np.array([[1], [2], [3]])
sum = array1 + array2
print(sum)'''
 #prgm2
'''import numpy as np
array1 = np.array([1, 2, 3])
number = 5
sum = array1 + number
print(sum)'''

#Numpy matrix operations::
'''import numpy as np
matrix1 = np.array([[1, 3],
                    [5, 7]])
matrix2 = np.array([[2, 3, 5],
                    [7, 14, 21],
                    [1, 3, 5]])
print("2*2 Matrix:\n",matrix1)
print("3*3 Matrix:\n",matrix2)'''
#prgm2
import numpy as np
'''matrix1 = np.array([[1, 3],
                   [5, 7]])
matrix2 = np.array([[2, 6],
                    [4, 8]])
result = np.dot(matrix1, matrix2)
print("matrix1 * matrix2: \n",result)'''
#prgm3
'''import numpy as np
matrix1 = np.array([[1, 3],
                    [5, 7]])
result = np.transpose(matrix1)
print(result)'''
#prgm5
import numpy as np
'''matrix1 = np.array([[1, 3, 5],
                    [7, 9, 2],
                    [4, 6, 8]])
result = np.linalg.inv(matrix1)
print(result)'''
#prgm6
'''import numpy as np
matrix1 = np.array([[1, 2, 3],
                   [4, 5, 1],
                   [2, 3, 4]])
result = np.linalg.det(matrix1)
print(result)'''

#Flatten Matrix in Numpy
#prgm7
'''import numpy as np
matrix1 = np.array([[1, 2, 3],
                    [4, 5, 7]])
result = matrix1.flatten()
print("Flattened 2*3 matrix:", result)'''
#prgm8
#Numpy set operations
'''import numpy as np
A = np.array([1, 3, 5])
B = np.array([0, 2, 3])
result = np.union1d(A, B)
print(result)'''

#prgm9
'''import numpy as np
A = np.array([1, 3, 5])
B = np.array([0, 2, 3])
result = np.intersect1d(A, B)

print(result)'''

#prgm3
'''import numpy as np
A = np.array([1, 3, 5])
B = np.array([0, 2, 3])
result = np.setxor1d(A, B)
print(result)'''

#prgm5
'''import numpy as np
array1 = np.array([1,1,2,2,4,7,7,3,5,2,5])
result = np.unique(array1)
print(result)'''

#Numpy Vectorization::
#prgm6
'''import numpy as np
array1 = np.array([1, 2, 3, 4, 5])
number = 10
result = array1 + number
print(result)'''
#prgm7
'''import numpy as np
array1 = np.array([[1, 2, 3], [4, 5, 6]])
array2 = np.array([[0, 1, 2],[0, 1, 2]])
array_sum = array1 + array2
print("Sum between two arrays:\n", array_sum)'''

#Numpy Boolean Indexing::
#prgm1
'''import numpy as np
array1 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
boolean_mask = array1 % 2 != 0
result = array1[boolean_mask]
print(result)'''

#prgm2
'''import numpy as np
array1 = np.array([1, 2, 4, 9, 11, 16, 18, 22, 26, 31, 3, 47, 51, 52])
boolean_mask = (array1 < 10)| (array1 > 40)
result = array1[boolean_mask]
print(result)'''

#prgm3
'''import numpy as np
numbers = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
numbers_copy = numbers.copy()
numbers_copy[numbers % 2 == 0] = 0
print(numbers_copy)'''

#prgm4
'''import numpy as np
array1 = np.array([[1, 7, 9],
                   [14, 19, 21],
                   [25, 29, 35]])
boolean_mask = array1 < 9
result = array1[boolean_mask]
print(result)'''

#Numpy Fancy Indexing::
#prgm1
'''import numpy as np
array1 = np.array([1, 2, 3, 4, 5, 6, 7, 8])
select_elements = array1[[1, 2, 5, 7]]
print(select_elements)'''

#prgm2
'''import numpy as np
array1 = np.array([1, 2, 3, 4, 5, 6, 7, 8])
simple_indexing = array1[3]
print("Simple Indexing:",simple_indexing)
fancy_indexing = array1[[1, 2, 5, 7]]
print("Fancy Indexing:",fancy_indexing)'''

#prgm3
'''import numpy as np
array1 = np.array([3, 2, 6, 1, 8, 5, 7, 4])
indices = [1, 3, 6]
new_values = [10, 20, 30]
array1[indices] = new_values
print(array1)'''