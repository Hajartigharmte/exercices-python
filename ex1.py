age=int(input ("entrez votre age:"))
if(age>0 and age<=12):
    print("Enfant")
elif(age>=13 and age<=17):
    print("Adolescent")
elif(age>=18 and age<=64):
    print("Adulte")
else:
    print("Senior")