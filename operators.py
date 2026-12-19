#SIMPLE CALCULATOR

a = float(input("enter the first number = "))
b = float(input("enter the second number = "))


print("Addition = " , a+b)
print("substration = ", a-b)
print("multiplication = ", a*b)

if b != 0:
	print("division = ", a/b)
	
else:
	print("division is not possible")


#AREA OF GEOMETRIC SHAPE 

a = float(input("enter the first number = "))
b = float(input("enter the second number = "))

print("Area of rectangle = " , a*b)
print("Area of square = " , a*a)
print("Area of circle = ", 3.14*a*a)


#CALCULATE SIMPLE INTEREST

Principle = float(input("enter the no. = "))
Rate = float(input("enter the no. = "))
Time = float(input("enter the no. = "))

Simple_interest = (Principle*Rate*Time)/100
Total_amount = Principle+Simple_interest

print("Simple interest is = ", Simple_interest)
print("Total amount is = ", Total_amount)