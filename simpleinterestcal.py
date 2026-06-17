def Simple_interest():
    principle=int(input("Enter principle"))
    rate=int(input("Enter your rate"))
    time=int(input("Enter your time"))
    si= principle * rate * time/100
    print("Simple interest:",si)

Simple_interest()