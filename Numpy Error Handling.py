#Error Handling
#prgm1
'''import numpy as np
np.seterr(divide='raise')
array1 = np.array([1, 2, 3])
array2 = np.array([0, 2, 0])
result = np.divide(array1, array2)
print(result)'''
#prgm2
'''import numpy as np
np.seterr(over='raise')
calc1 = np.exp(1000)
print(calc1)'''
#prgm3
'''import numpy as np
np.seterr(invalid='raise')
x = np.sqrt(-1)'''
#prgm4
import numpy as np
'''array1 = np.array([1, 4, 3])
array2 = np.array([0, 2, 0])
try:
    result = array1/array2
except ZeroDivisionError as e: 
    print("error: Cannot divide by zero")'''
#prgm5
import numpy as np

'''result = np.datetime64('now')
print("Current date and time:")
print(result)'''
#prgm6
'''date_today = np.datetime64('today', 'D')
print("Today's date:")
print(date_today)'''
#prgm7
'''year = np.datetime64('2023', 'Y')
month = np.datetime64('2023-04', 'M')
day = np.datetime64('2023-04-29', 'D')
hour = np.datetime64('2023-04-29T10', 'h')
minute = np.datetime64('2023-04-29T10:30', 'm')
second = np.datetime64('2023-04-29T10:30:15', 's')
print("Year: ", year)
print("Month: ", month)
print("Day: ", day)
print("Hour: ", hour)
print("Minute: ", minute)
print("Second: ", second)'''
#prgm8
'''from datetime import datetime
dt64 = np.datetime64('2023-01-29T12:34:56')
dt = dt64.astype(datetime)
print(dt)'''
#prgm9
'''from datetime import datetime
dt = datetime(2023, 4, 29, 12, 34, 56)
dt64 = np.datetime64(dt) 
print(dt64)'''
#prgm10
'''dates = np.arange('2023-04-01', '2023-04-11', dtype='datetime64[D]')
print(dates)'''  
#prgm11
'''import numpy as np
today = np.datetime64('today')
tomorrow = today + np.timedelta64(1, 'D')
date1 = np.datetime64('2023-05-01')
date2 = np.datetime64('2023-04-01')
num_days = date1 - date2
print("Today's date:", today)
print("Tomorrow's date:", tomorrow)
print("Number of days between", date1, "and", date2, "is", num_days)'''
#prgm12
array1 = np.array([10,20,30,40,50])
print(array1)

