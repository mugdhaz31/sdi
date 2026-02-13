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