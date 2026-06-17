try:
    num1=int(input("Enter Number:"))
    print(10//num1)
except ValueError:
    print("Num1 is not an integer value")
except ZeroDivisionError:
    print("Can not be divided by zero")
    