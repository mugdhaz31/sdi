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