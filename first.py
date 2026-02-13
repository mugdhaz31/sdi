#var = 10
#print(type(var))
#var = "mugs"
#print(type(var))


#str = "Mugdha Zope"
#print(str.split(" "))

#splitting special characters
# import re
# arr = "Apple$hello%,hi"
# updated = re.split(r"\W+", arr)
# print(updated)

#copying array
# data = [12,23,45,78,10,5]
# data1 =data.copy()
# print(data1)

# empid = set([1001,1002,1003,1004,1005])
# print(empid)

var = set("hello")
print(len(var))
print(var)
var.add("python")
var.add("java")
var.add("spring")
print("java" in var)
# item = input("Enter word to search: ")
# if item in var:
#     print(item , "is availabe")
# else:
#     print("not present")    
var.remove("python")
print(var)
print(var.pop())
print(var.pop())
print(len(var))