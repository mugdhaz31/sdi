#Activity 1:
#Design an algorithm that performs the following operations –
#Consider we have 3 variables a, b and c.
#Data movement to be done as below
#Move original content of a -> to b
#Move original content of b -> to c
#Move original content of c -> to a
#Example – If initial values of a, b and c is as below
#a = 10, b = 20, c = 30
#After change
#a = 30, b = 10, c = 20

a= 10
b = 20
c = 30

temp = a
a = b
b = temp

temp = c
c = a
a = temp

print(a,b,c)

#Activity 2:
#Given a set of 3 student’s examination marks (in the range from 0 to 100), make a count
# of the number of students that have passed the exam. A pass is awarded if the students 
# mark is greater than or equal to 35.

marks = [56,34,90]
count = 0
for i in marks :
    if(i>=35):
        count = count + 1
print(count)

#Activity 3:
#Design an algorithm that reads a list of 5 numbers (both +ve and –ve) and 
#makes a count of the number of negative and non-negative numbers in the list.
#Note – 0 must be considered as a +ve number in this algorithm.

numbers = [0,10,-5,66,-52]
negative = 0
positive = 0
for i in numbers:
    if(i>=0):
        positive = positive + 1
    else:
        negative = negative + 1
print(positive , negative)

#Activity 4:
#Design an algorithm that reads a number from the user and tells if it is even
#or odd or a zero.

print("Enter a number : ")
n = int(input())
if(n % 2 == 0):
    print("Even")
else:
    print("Odd")
    
#Activity 5:
#Given a set of 3 numbers, design an algorithm that adds these numbers and returns 
#the resultant sum

set = [1,2,3]
sum = 0
for i in set:
    sum = sum + i
print(sum)

#Activity 6:
# Design an algorithm to count the number of digits in a given number.
# Example –
# If the number entered is 12345
# The output is 5 digits
# In the number entered is 123
# The output is 3 digits

n = 12345
count = 0
while (n > 0):
    count = count+1
    n = n//10
print(count)

# Activity 7:
# Design an algorithm which accepts a set of N (consider N to be 30) student’s examination marks (in the range of 0 to 100).
# Then make a count of the number of students that obtain each possible mark (i.e.; 
# count of how many students scored 0, count of how many students scored 1, …. till count of how many students scored 100)
 
marks_count = [0] * 101  
for i in range(10):
    mark = int(input("Enter mark (0 to 100): "))
    if 0 <= mark <= 100:
        marks_count[mark] += 1
    else:
        print("Invalid mark")
for m in range(101):
    print("Students who scored", m, "=", marks_count[m])
   
# Activity 8:
# Design an algorithm which accepts a decimal integer and then displays its corresponding binary representation.

n = int(input("Enter a decimal integer: "))
if n == 0:
    print("Binary representation: 0")
else:
    binary = ""
    
    while n > 0:
        remainder = n % 2
        binary = str(remainder) + binary
        n = n // 2
    print(binary)


# Activity 9:
# Design an algorithm which accepts a binary representation of a number and then displays its corresponding decimal equivalent.

b = int(input("Enter a binary number: "))
decimal = 0
base = 1
while b > 0:
    digit = b % 10
    decimal = decimal + (digit * base)
    base = base * 2
    b = b // 10
print( decimal)


# Activity 10:
# Design an algorithm which accepts a number from the user and displays its smallest exact divisor other than one.

num = int(input("Enter a number: "))
for i in range(2, num + 1):
    if num % i == 0:
        print("Smallest exact divisor other than 1 is:", i)
    else:
        print("No divisor found")

