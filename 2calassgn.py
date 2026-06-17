def calculator():
    try:
        num1=float(input("Enter Number:"))
        num2=float(input("Enter Number:"))
        
        print("Select An Operand")
        print("1. +")
        print("2. -")
        print("3. *")
        print("4. /")

        choice=input("Select operation(1-4):")

        if choice=="1":
            print("Result:",num1+num2)
        elif choice=="2":
            print("Result:",num1-num2)
        elif choice=="3":
            print("Result:",num1*num2)
        elif choice=="4":
            try:
                result = num1/num2
                print("Result:",result)
            except ZeroDivisionError:
                print("Error!: Sorry,Number cannot be divided by zero!")
        else:
                print("Invalid Choice!")
    except ValueError:
        print("Error: Please enter valid numbers!")

calculator()