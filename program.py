# Activity 1: 
# Design an algorithm to accept 10 integer elements for an array and print the sum of all the elements. 

def accept():
    arr = []
    sum = 0
    for i in range (10):
        num = int(input("Enter a number: "))
        arr.append(num)
        sum = sum + arr[i]
    print(sum)
accept()


# Activity 2: 
# Design an algorithm to accept 20 integer elements for an array and print the maximum 3 and minimum 3 elements from the array. 
# Note: Sorting of array elements are not expected as part of this activity. 

import sys
arr = []
print("Enter 20 integer elements:")
for i in range(20):
    num = int(input())
    arr.append(num)
max1 = max2 = max3 = -sys.maxsize
min1 = min2 = min3 = sys.maxsize
for num in arr:
    if num > max1:
        max3 = max2
        max2 = max1
        max1 = num
    elif num > max2:
        max3 = max2
        max2 = num
    elif num > max3:
        max3 = num
    if num < min1:
        min3 = min2
        min2 = min1
        min1 = num
    elif num < min2:
        min3 = min2
        min2 = num
    elif num < min3:
        min3 = num
print("Maximum 3 elements:", max1, max2, max3)
print("Minimum 3 elements:", min1, min2, min3)



# Activity 3: 
# Design an algorithm to accept 10 integer elements for an array and then rearrange the elements in the array in reverse order. The reversed array must be displayed as output. 

arr = []
print("Enter 10 integer elements:")
for i in range(10):
    num = int(input())
    arr.append(num)
start = 0
end = 9
while start < end:
    arr[start], arr[end] = arr[end], arr[start]
    start += 1
    end -= 1
print("Reversed array:")
for num in arr:
    print(num, end=" ")

# Activity 4: 
# Design an algorithm which accepts a set of N (consider N to be 30) student’s examination marks (in the range of 0 to 100). Then make a count of the number of students that obtain each possible mark (i.e.; 
# count of how many students scored 0, count of how many students scored 1, …. till count of how many students scored 100) 

N = 30
marks = []
count = [0] * 101   # 0 to 100
print("Enter marks of 30 students:")
for i in range(N):
    m = int(input())
    if 0 <= m <= 100:
        marks.append(m)
        count[m] += 1
    else:
        print("Invalid mark")
        exit()
print("\nCount of students for each mark:")
for i in range(101):
    if count[i] > 0:
        print("Marks", i, ":", count[i], "student(s)")

# Activity 5: 
# Modify the algorithm written in Activity 4 in order to get count of students in a specific range of marks as defined below. 
# Range of marks: 
# 0 to 10% 
# 11% to 20% 
# ; 
# ; 
# ; 
# 91% to 100%

N = 30
r1 = r2 = r3 = r4 = r5 = r6 = r7 = r8 = r9 = r10 = 0
print("Enter marks of 30 students:")
for i in range(N):
    m = int(input())
    if 0 <= m <= 10:
        r1 += 1
    elif 11 <= m <= 20:
        r2 += 1
    elif 21 <= m <= 30:
        r3 += 1
    elif 31 <= m <= 40:
        r4 += 1
    elif 41 <= m <= 50:
        r5 += 1
    elif 51 <= m <= 60:
        r6 += 1
    elif 61 <= m <= 70:
        r7 += 1
    elif 71 <= m <= 80:
        r8 += 1
    elif 81 <= m <= 90:
        r9 += 1
    elif 91 <= m <= 100:
        r10 += 1
    else:
        print("Invalid marks")
print("\nCount of students in each range:")
print("0-10   :", r1)
print("11-20  :", r2)
print("21-30  :", r3)
print("31-40  :", r4)
print("41-50  :", r5)
print("51-60  :", r6)
print("61-70  :", r7)
print("71-80  :", r8)
print("81-90  :", r9)
print("91-100 :", r10)

#  Activity 6: 
# Design an algorithm to calculate the factorial of a number N. The value of N is provided as an input by the user. 

N = int(input("Enter a number: "))
if N < 0:
    print("Factorial not defined for negative numbers")
else:
    fact = 1
    for i in range(1, N + 1):
        fact = fact * i
    print("Factorial of", N, "is:", fact)

# Activity 7: 
# Design an algorithm which accepts 10 integer values, calculates the average and prints it.

total = 0
print("Enter 10 integer values:")
for i in range(10):
    num = int(input())
    total += num
average = total / 10
print("Average is:", average)

# Activity 8: 
# A train running at the speed of x km/hr crosses a pole in y seconds. Design an algorithm to accept x and y as inputs from the user and then calculate the length of the train. 
# Note: values of x and y must be positive and non-zero. 

x = float(input("Enter speed of train (km/hr): "))
y = float(input("Enter time taken to cross pole (seconds): "))
if x <= 0 or y <= 0:
    print("Invalid input")
else:
    speed_mps = x * (5/18)
    length = speed_mps * y
    print("Length of the train is:", length, "meters")

# Activity 9: 
# A train X m long passes a man, running at 5 km/hr in the same direction in which the train is going, in Y seconds. Design an algorithm to accept the values of X and Y as input from the user and then calculate the speed of the train. 
# Note: values of X and Y must be positive and non-zero.

X = float(input("Enter length of train (meters): "))
Y = float(input("Enter time taken (seconds): "))
if X <= 0 or Y <= 0:
    print("Invalid input")
    man_speed = 5 * (5/18)
    rel_speed = X / Y
    train_speed_mps = rel_speed + man_speed
    train_speed_kmph = train_speed_mps * (18/5)
    print("Speed of the train is:", train_speed_kmph, "km/hr")

# Activity 10: 
# Two goods train each 500 m long, are running in opposite directions on parallel tracks. Their speeds are X km/hr and Y km/hr respectively. Design an algorithm to accept the values of speed X and Y from the user and find the time taken by the slower train to pass the driver of the faster one. 
# Note: values of X and Y must be positive and non-zero 

X = float(input("Enter speed of first train: "))
Y = float(input("Enter speed of second train: "))
if X <= 0 or Y <= 0:
    print("Invalid input. Values must be positive and non-zero.")
else:
    speed1 = X * (5/18)
    speed2 = Y * (5/18)
    relative_speed = speed1 + speed2
    time = 500 / relative_speed
    print("Time taken by slower train to pass the driver of the faster one:", time, "seconds")
