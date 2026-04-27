'''import pandas as pd
import numpy as np
array = np.array([10, 20, 30, 40, 50])
s = pd.Series(array)
print(s)'''

'''import pandas as pd
import numpy as np'''
'''arr = np.array(['a', 'b', 'c', 'd'])
s = pd.Series(arr,
              index = ['First', 'second', 'Third', 'Fourth'])
print(s)'''

'''s = pd.Series(50, index = [0, 1, 2, 3, 4])
print(s)'''

#Creating a series from a Dictionary
'''import pandas as pd
import numpy as np
d = {'Name' : 'Anu', 'ILPteam' : 'MI', 'Runs' : 1500}
s = pd.Series(d)
print(s)'''

#Mathematical operations in Series
'''import pandas as pd
import numpy as np
s = pd.Series([1, 2, 3, 4, 5])
print('To Multiply all values in a series by 2')
print('--------------------------------------')
print(s*2)
print('To find Square of all the values in a series')
print('-----------------------------------------')
print(s**2)
print('To print all the values in a series that are greater than 2')
print('-------------------------------------------')
print(s[s>2])'''

'''import pandas as pd
import numpy as np
s1 = pd.Series([1, 2, 3, 4, 5], index = ['a', 'b', 'c', 'd', 'e'])
s2 = pd.Series([10, 20, 30, 40, 50], index = ['a', 'b', 'c', 'd', 'e'])
s3 = pd.Series([5, 14, 23, 32], index = ['a', 'b', 'c', 'd'])
print('To add Series1 & Series2')
print('------------------------------------------')
print(s1+s2)
print('To Add Series2 & Series3')
print('------------------------------------------')
print(s2+s3)
print('To add Series2 & Series3 and Filled Non matching Index with 0')
print('------------------------------------------')
print(s2,add(s3,fill_value = 0))'''

#Head and tail functions in Series
'''import pandas as pd
import numpy as np
arr = np.array([10,15,18,22,55,42,48,97])
s = pd.Series(arr)
print(s.head())
print(s.head(4))'''

#tail()
'''import pandas as pd
import numpy as np
arr = np.array([10, 20, 30, 40, 50, 60, 70, 80])
s = pd.Series(arr)
print(s.tail())
print(s.tail(2))'''

#Selection in series 1. loc index lable:
'''import pandas as pd
import numpy as np
arr = np.array([10,15,18,22,55,77])
s = pd.Series(arr)
print(s)
print(s.loc[:2])
print(s.loc[3:4])
s.loc[2:3]'''

#Selection using iloc index lable:
'''import pandas as pd
import numpy as np
arr = np.array([10,15,18,22,55,77])
s = pd.Series(arr)
print(s)
print(s.iloc[:2])
print(s.iloc[3:4])
s.iloc[2:3]'''

#Selection using[]:
'''import pandas as pd
import numpy as np
arr = np.array([10,15,18,22,55,77])
s = pd.Series(arr)
print(s)
print(s[1])
print('\n')
print(s[3:4])
s[:3]'''

#Indexing in series
'''import pandas as pd
import numpy as np
arr = np.array(['a','b','c','d'],)
s = pd.Series(arr,index = ['first','second','third','fourth'])
print(s)
print('\n index in Series are:::')
print(s.index)'''

#Slicing in series
'''import pandas as pd
import numpy as np
arr = np.array([10,15,18,22,25,77])
s = pd.Series(arr,index=['A','B','C','D','E','F'])
print(s)
print(s[1:5:2])
print(s[0:6:2])'''


#DATA FRAME
'''import pandas as pd
df = pd.DataFrame()
print(df)'''

'''import pandas as pd'''
'''s = pd.Series(['a','b','c','d'])
df = pd.DataFrame(s)
print(df)'''

#Date frame from Dictionary of series
import pandas as pd
name = pd.Series(['Hardik','virat'])
team = pd.Series(['MI','RCB'])
dic={'Name':name,'Team':team}
df = pd.DataFrame(dic)
print(df)