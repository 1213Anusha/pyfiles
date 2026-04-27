#prgm1
'''def add_two_numbers(a, b):
    return a + b
result = add_two_numbers(5, 3)
print("Sum:", result)'''

#prgm2
'''def max_of_two(a, b):
    if a > b:
        return a
    else:
        return b
result = max_of_two(10, 20)
print("Maximum:", result)'''

#prgm3
'''def max_of_two(a, b):
    if a > b:
        return a
    else:
        return b
    
result = max_of_two(10, 20)
print("Maximum:", result)'''

#prgm4
'''def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)'''
#prgm5
'''def is_palindrome(s):
    return s == s[::-1]
result = is_palindrome("radar")
print("Is 'radar' a palindrome?", result)'''

#prgm6
'''def sum_of_list(lst):
    total = 0
    for num in lst:
        total += num
    return total
numbers = [1, 2, 3, 4, 5]
result = sum_of_list(numbers)
print("Sum of list:", result)'''

#prgm7
'''def string_length(s):
    length = 0
    for char in s:
        length += 1
    return length
result = string_length("Hello")
print("Length of 'Hello':", result)'''

#prgm8
'''def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
result = celsius_to_fahrenheit(25)
print("25°C in Fahrenheit is:", result)'''

#prgm9
'''def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
        return True
result = is_prime(11)
print("Is 11 prime?", result)'''

#prgm10
'''def gcd(a, b):
    while b:
        a, b = b, a % b
        return a
result = gcd(48, 18)
print("GCD of 48 and 18 is:", result)'''

#prgm 11
'''def check_number(n):
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    else:
        return "zero"
result = check_number(-5)
print("The number is:", result'''

'''marks = {"physics":75, "chemistry":81, "maths":78, "CS":70}
print(marks)'''

'''marks = dict(zip(("Physics","Chemistry","Maths","CS"),(75,78,81,70)))
print(marks)'''

'''for i in range(0, 101,):
    if i % 2 == 0:
        print(i)'''

'''char = input ("Enter a character:") 
if char.isupper():
      print("Uppercase letter")
elif char.islower():
      print("Lowercase letter")
else:
      print("Not a letter")'''

hours = int(input("Enter parking hours: "))

if hours <= 2:
    price = hours * 20
elif hours <= 5:
    price = hours * 15
else:
    price = hours * 10

print("Parking cost:", price)