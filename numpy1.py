#prgm1
'''import numpy as np
list1 = [2, 4, 6, 8]
array1 = np.array(list1)
print(array1)'''

#prgm2
'''import numpy as np
array1 = np.zeros(4)
print(array1)'''

#prgm4
'''import numpy as np
array1 = np.arange(5)
print("Using np.arange(5):", array1)
array2 = np.arange(1, 9, 2)
print("Using np.arange(1, 9, 2):",array2)'''

#prgm5
'''import numpy as np
array1 = np.random.rand(5)
print(array1)'''

#prgm6
'''import numpy as np
array1 = np.empty(4)
print(array1)'''

#prgm7
'''import numpy as np
array1 = np.array([[1, 2, 3, 4],
                  [5, 6, 7, 8]])
print(array1)'''

#prgm8
'''import numpy as np

array1 = np.array([[[1, 2, 3, 4],
                [5, 6, 7, 8], 
                [9, 10, 11, 12]],
                     
                [[13, 14, 15, 16], 
                 [17, 18, 19, 20], 
                 [21, 22, 23, 24]]])
print(array1)'''

#prgm9
'''import numpy as np
array1 = np.zeros((2, 3))
print("2-D Array: ")
print(array1)

array2 = np. zeros((2, 3, 4))
print("\n3-D Array: ")
print(array2)'''

#prgm10
'''import numpy as np
numpy_array = np.full((2, 2), 5)
print("Array:", numpy_array)'''

#prgm11
'''import numpy as np
array1 = np.random.rand(2, 2)
print("2-D Array: ")
print(array1)
array2 = np.random.rand(2, 2, 2)
print("\n3-D Array: ")
print(array2)'''

#prgm12
'''import numpy as np
array1 = np.empty((2, 2))
print("2-D Array:")
print(array1)
array2 = np.empty((2, 2, 2))
print("\n3-D Array: ")
print(array2)'''

#prgm13
'''import numpy as np
array1 = np.array([2, 4, 6])
print(array1.dtype)'''

#prgm14
'''import numpy as np
int_array = np.array([-3, -1, 0, 1])
float_array = np.array([0.1, 0.2, 0.3])
complex_array = np.array([1+2j, 2+3j, 3+4j])
print(int_array.dtype)
print(float_array.dtype)
print(complex_array.dtype)'''

#prgm15
'''import numpy as np
array1 = np.array([1, 3, 7], dtype='int8')
array2= np.array([2, 4, 6], dtype='uint16')
array3 = np.array([1.2, 2.3, 3.4], dtype='float32')
array4 = np.array([1+2j, 2+3j, 3+4j], dtype='complex64')
print(array1, array1.dtype)
print(array2, array2.dtype)
print(array3, array3.dtype)
print(array4, array4.dtype)'''

#prgm16 similar to 15 prgm skip
#prgm17
'''import numpy as np
int_array = np.array([1, 3, 5, 7])
float_array = int_array.astype('float')
print(int_array, int_array.dtype)

print(float_array, float_array.dtype)'''

#prgm18
'''import numpy as np
array1 = np.array([[2, 4, 6],
                   [1, 3, 5]])
print(array1.ndim)'''

#prgm19
'''import numpy as np
array1 = np.array([[1, 2, 3],
                   [6, 7, 8]])
print(array1.size)'''

#prgm20
'''import numpy as np
array1 = np.array([[1, 2, 3],
                   [6, 7, 8]])
print(array1.shape)'''

#prgm21
'''import numpy as np
array1 = np.array([6, 7, 8])
print(array1.dtype)'''

#prgm22
'''import numpy as np
array1 = np.array([6, 7, 8, 10, 13])
array2 = np.array([6, 7, 8, 10, 13], dtype=np.int32)
print(array1.itemsize)
print(array2.itemsize)'''

#prgm23
'''import numpy as np
array1 = np.array([6, 7, 8])
array2 = np.array([[1, 2, 3],
                   	    [6, 7, 8]])

# print memory address of array1's and array2's data
print("\nData of array1 is: ",array1.data)
print("Data of array2 is: ",array2.data)'''

#prgm24
'''import numpy as np
array1 = np.array([1, 3, 5], 
                  [7, 9, 11])
np.save('file1.npy', array1)'''

#prgm25
'''import numpy as np
loaded_array = np.load('file1.npy')
print(loaded_array)'''

#prgm26
'''import numpy as np
array2 = np.array([[1, 3, 5],
                   [7, 9, 11]])
np.savetxt('file2.txt', array2)'''

#prgm27
'''import numpy as np
loaded_array = np.loadtxt('file2.txt')
print(loaded_array)'''

#prgm28
'''import numpy as np
array1 = np.array([1, 3, 5, 7, 9])
print(array1[0])
print(array1[2])
print(array1[4])'''


