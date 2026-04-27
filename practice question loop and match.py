#write a prgm to print numbers from 1 to 20 using a for loop
'''n = 21
for i in range(1, n):
    print(i)'''

#write a prgm to print evn numbers between 1 and 50 using a while loop
'''i = 2
while i <= 50:
    if i % 2 == 0:
        print(i)
        i = i + 2'''

#write a prgm that calculates the sum of all numbers from 1 to 100.
'''sum = 0
i = 1
while i <= 100:
    sum = sum + 1
    i = i + 1
    print(i)'''

#write a prgm to print the multiplication table of a given number.
num = int(input("Enter a number: "))
i = 1
while i <= 10:
    print(num, "x", i, "=", num * i)
    i = i + 1
