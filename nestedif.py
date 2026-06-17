#Nested IF
#Voting authentication system

age=int(input("Enter your age:"))
is_verify=True

if age >=18:
    if is_verify==True:
       print("You are verified")
    else: print("You are not verified")
else:print("You can go home,you are underaged")