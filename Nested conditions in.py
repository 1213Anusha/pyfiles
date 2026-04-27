#prgm 1
'''num = int(input("Enter a number: "))
if num >= 0:
    if num == 0:
         print("Number is zero")
    else:
        print("Number is positive")
else:
         print("Number is Negative")'''

#prgm 2
'''a, b, c = map(int, input("Enter three numbers: ").split())
if a > b:
    if a > c:
        print(f"Largest number is {a}")
    else:
        print(f"Largest number is {c}")
else:
        if b > c:
             print(f"Largest number is {b}")
        else:
             print(f"Largest number is {c}")'''

#prgm 3
'''num = int(input("Enter a number: "))
if num % 2 == 0:
     if num > 0:
          print("Even and Positive")
     else:
          print("Even and Negative")
else:
     if num > 0:
          print("Odd and Positive")
     else:
          print("Odd and Negative")'''

#prgm 4
'''age = int(input("Enter age: "))
if age >= 18:
     if age >= 65:
        print("Eligiible to vote (Senior Citizen)")
     else:
       print("Eligible to vote (Adult)")
else:
     print("Not eligible to vote")'''

#prgm 5
'''year = int(input("Enter a year: "))
if year % 4 == 0:
     if year % 100 == 0:
        print("Leap year")
 else:
           print("Not a Leap year")
else:
 print("Leap year")
     else:'''

#prgm 6
'''marks = int(input("Enter marks: "))
if marks >= 90:
   if marks >= 95:
         print("Grade: A+")
   else:
        print("Grade: A")
elif marks >= 80:
     print("Grade: B")
elif marks >= 70:
     print("Grade: C")
else:
 
     print("Fail")'''
     
#prgm 7
'''a, b, c = map(int, input("Enter three sides of the triangle: ").split())
if a == b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")'''

#prgm 8
'''char = input("Enter a character: ").lower()
if char in "aeiou":
    print("Vowel")
else:
    print("Consonant")''' 

#prgm 10
'''num = int(input("Enter a number: "))
if num % 5 == 0:
    if num % 11 == 0:
       print("Divisible by both 5 and 11")
    else:
         print("Divisible by 5 but not 11")
else:
    print("Not divisible by 5 and 11")'''

#prgm 9
'''age = int(input("Enter age: "))
if age < 13:
    print("Child")
elif age < 20:
    print("Teenager")
else:
    print("Adult")'''

#prgm 11
'''num = int(input("enter a number: "))
if num % 3 == 0:
    if num % 7 == 0:
       print("Multiple of both 3 and 7")
    else:
        print("Multiple of 3")
elif num % 7 == 0:
     print("Multiple of 7")
else:
    print("Not a multiple of 3 or 7")'''

#prgm 12
b'''mi = float(input("Enter BMI: "))
if bmi < 18.5:
    print("Underweight")
elif bmi < 24.9:
    print("Normal weight")
elif bmi < 29.9:
    print("Overweight")
else:
    print("Obese")'''

#prgm 13
'''units = int(input("Enter electricity units: "))
if units <= 100:
    bill = units * 1.5
elif units <= 300:
    bill = (100 * 1.5) + (units - 100) * 2.5
else:
    bill = (100 * 1.5) + (200 * 2.5) + (units - 300) * 3.5
    print(f"Total Bill: ${bill}")'''

#prgm 14
'''salary = int(input("Enter salary: "))
experience = int(input("Enter years of experienceL: "))
if experience > 5:
    bonus = salary * 0.10
elif experience > 3:
    bonus = salary * 0.05
else:
    bonus = 0
    print(f"Bonus: ${bonus}")'''  

#prgm 15
'''num = int(input("Enter a number: "))
if 10 <= num <= 50:
    print("Within range")
else:
    print("Out of range")'''
         
#prgm 16
'''age = int(input("Enter age: "))
if age < 5:
    print("Free Entry")
elif age < 18:
    print("Child Ticket: $10")
elif age < 60:
    print("Adult Ticket: $20")
else:
    print("Senior Citizen Ticket: $15")'''

#prgm 17
'''a, b, c = map(int, input("Enter three angles: ").split())
if a + b + c == 180:
    print("Valid Triangle")
else:
    print("Invalid Triangle")'''

#prgm 18
'''signal = input("Enter signal color(Red, Yellow, Green): ").lower()
if signal == "red":
    print("Stop")
elif signal == "yellow":
    print("Get Ready")
elif signal == "green":
    print("Go")
else:
    print("Invalid Signal")'''  

#prgm 19
'''balance = 1000
amount = int(input("Enter withdrawal amount: "))
if amount <= balance:
    if amount % 100 == 0:
        balance -= amount
        print(f"Transaction successful. New Balance: ${balance}")
    else:
        print("Enter amount in multiples of 100")
else:
    print("Insufficient balance")'''

#prgm 20
password = input("Enter password: ")
if len(password) >= 8:
    if any(char.isdigit() for char in password):
        if any(char.isupper() for char in password):
            print("Strong Password")
        else:
            print("Add at least one uppercase letter")
    else:
       print("Password too short")

        