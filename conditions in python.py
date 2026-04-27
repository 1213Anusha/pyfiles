#Prgm1
'''number = 6
if number > 5:
    print(number * number)
    print('Next lines of code')'''
    
#Prgm2
'''password = input('Enter password')
if password == "PYnative@#29":
    print("Correct password")
else:
    print("Incorrect Password")'''

#Prgm3
'''def user_check(choice):
    if choice == 1:
        print("Admin")
    elif choice == 2:
        print("Editor")
    elif choice == 3:
        print("Guest")
    else:
        print("Wrong entry")
user_check(1)
user_check(2)
user_check(3)
user_check(4)'''

#prgm4
'''num1 = int(input('Enter first number'))
num2 = int(input('Enter second number'))
if num1 >= num2:
    if num1 == num2:
        print(num1, 'and', num2, 'are equal')
    else:
        print(num1, 'is smaller than',num2)
else:
   print(num1, 'is smaller than',  num2)'''

#prgm5
'''x = 1
while x <= 5:
    print(x,end="");
x = x+1'''

#prgm6 operators
'''x = 10
y = 5
z = 2'''
#prgm 7
'''a = 4
b = 2
a += b
print(a)'''

'''a = 4
a -= 2
print (a)'''

'''a = 4
a *= 2
print(a)'''

'''a = 4
a /= 2
print(a)'''

'''a = 4
a **= 2
print(a)'''

'''a = 5
a %= 2
print(a)'''

'''a = 4
a //= 2
print(a)'''

#prgm 8
'''print(True and False)'''
'''print(True and True)'''
'''print(False and False)'''
'''print(False and True)'''

#actual use in code
'''a = 2
b = 4
#Logical and
if a > 0 and b > 0:
    #both conditions are true
    print(a * b)
else:
    print("Eat dairymilk Do nothing")'''

#actual use in code
'''a = 2
b = 4
#Logical and
if a > 0 or b < 0:
    #at least one expression is true so conditions is true
    print(a + b)
else:
    print("Do nothing")'''

#prgm10
'''print(10 or 20)'''
'''print(10 or 5)'''
'''print(100 or 300)'''

#prgm11
'''print(not False)'''
'''print(not True)'''

#actual use in code
'''a=0
if not a:
    #a is True so expression is False
     print(a)
else:
    print("Do nothing")'''

#prgm12
'''print(not 10)'''
'''print(not 1)'''
'''print(not 5)'''
'''print(not 0)'''

#prgm13
'''my_list = [11, 15, 21, 29, 50, 70]
number = 20
if number in my_list:
    print("number is present")
else:
    print("number is not present")'''

#prgm14
'''my_tuple = (11, 15, 21, 29, 50, 70)
number = 35
if number not in my_tuple:
    print("number is not present")
else:
    print("number is present")'''

#prgm15
'''x = 10
y = 11
z = 10
print(x is y)
print(x is z)'''

#prgm16
'''x = 10
y = 11
z = 10
print(x is not y)
print(x is not z)'''

#prgm17
'''num = 5
if num >= 0:
    print("Positive or Zero")
else:
    print("Negative number")'''

#prgm18
'''num = 5
if (num < 10):
    print("Num is smaller than 10")
    print("This statement will always be executed")'''

#prgm19
'''age = 18
if age >= 18:
    print("You can vote!")
else:
    print("You are too young to vote.")'''

#prgm20
#User input
'''temperature = float(input("Enter the current temperature in Celsius:"))
#Check if it's cold, moderate, or hot
if temperature < 10:
    print("It's cold outside. Dress warmly!")
elif 10 <= temperature < 25:
    print("The weather is moderate.")
else:
     print("It's hot outside. Stay cool!")'''

#prgm21
#User input
'''score = int(input("Enter your exam scre:"))
#Grade determination
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"
    print(f"Your grade is {grade}.")'''

#prgm22
#User input
'''age = int(input("Enter your age: "))
if age >= 18:
    print("You are an adult.")
    if age >= 65:
        print("You are eligible for senior discounts.")
    else:
        print("Enjoy your adulthood!")
else:
           print("you are a minor.")'''

#prgm23
'''price=int(input("Enter price"))
qty=int(input("Enter quantity"))
amt=price*qty
if amt>1000:
      print("10% discount applicable")
discount=amt*10/100
amt=amt-discount
print("amount payable:",amt)'''

#prgm24
'''price=int(input("enter price"))
qty=int(input("enter quantity"))
amt=price*qty
if amt>1000:
    print("10% discount applicable")
    discount=amt*10/100
    amt=amt-discount
else:
    print("5% discount applicable")
    discount=amt*5/100
    amt=amt-discount
    print("amount payable:",amt)'''

#prgm25
'''price=int(input("enter price"))
qty=int(input("enter quantity"))
amt=price*qty
if amt>1000:
    print("10% discount applicable")
    discount=amt*10/100
    amt=amt-discount
else:
    if amt>5000:
        print("5% discount applicable")
        discount=amt*5/100
        amt=amt-discount
    else:
        if amt>2000:
            print("2% discount applicable")
            discount=amt*2/100
            amt=amt-discount
        else:
            if amt>1000:
                print("1% discount applicable")
                discount=amt/100
                amt=amt-discount
            else:
                print("no discount applicable")
                print("amount payable:",amt)'''

#prgm26
'''price=int(input("Enter price"))
qty=int(input("enter quantity"))
amt=price*qty
if amt>10000:
    print("10% discount applicable")
    discount=amt*10/100
    amt=amt-discount
elif amt>5000:
    print("5% discount applicable")
    discount=amt*5/100
    amt=amt-discount
elif amt>2000:
    print("2% discount applicable")
    discount=amt*2/100
    amt=amt-discount
elif amt>1000:
     print("1% discount applicable")
     discount=amt/100
     amt=amt-discount
else:
    print("no discount applicable")
    print("amount payable:",amt)'''

#prgm27
'''a=int(input("Enter the a value"))
if a> 100:
    print("Above 100")
    if a > 1000:
        print("and also above 1000")
    else:
        print("and also below 1000")
else:
    print("Below 100")'''

#prgm28
'''number = int(input("Please type in a number: "))
if number < 0:
    print("The number is negative.")
    if number > 0:
        print("The number if positive.")
        if number == 0:
            print("The number is zero.")'''

#prgm29
'''password = input("Please type in a number: ")
if password == "kittycat":
    print("Your knew the password!")
    print("You must be either the intended user...")
    print("...or quite an accomplished hacker.")'''

#prgm30
age = int(input("Enter your age:"))
if age < 13: print("you are a child.")
elif age <20: print("You are a teenager.")
elif age < 60: print("Yor are an adult.")
else: print("you are a senior.")




