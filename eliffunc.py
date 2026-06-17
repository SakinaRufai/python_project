score=int(input("Enter your score:"))
def checker(score):
    if score>70:
        return "A"
    elif score>60:
        return "B"
    elif score>50:
        return "C"
    elif score>40:
        return "D"
    else:
        return "F"
print(checker(score))