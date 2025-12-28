x=int(input("Enter the value of x:"))
y=int(input("Enter the value of y:"))
try:
    sum=x+y
    divide=x/y
    print("sum of %d and %d = %d" %(x,y,sum))
    print("Divide of %d and %d = %d" %(x,y,divide))
except NameError:
    print("The inpur must be a number")
except ZeroDivisionError:
    print("Division by Zero")
finally:
    print("Succesfully Executed")
