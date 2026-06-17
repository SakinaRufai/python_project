#program to check bp
#systolic and diastolic

systolic=int(input("Entr your systolic level"))
diastolic=int(input("Enter your diastolic level"))

if systolic >60 and diastolic >80:
    print ("Your BP is low")
elif systolic >70 and diastolic >100:
    print ("Your BP is very low")
elif systolic >100 and diastolic >120:
    print ("Your BP is normal")
else:
    print("You are not normal,go for medical check up")