
age = int(input("Age "))
if(age>=21 and age<=40):
    qual=(input("Graduate/Post Graduate="))
    if(qual=="Graduate"):
        exp=int(input("Experience ="))
        if(exp>=2):
            print("Eligible")
        else:
            print("Not Eligible")
    else:
        exp=int(input("Experience ="))
        if(exp>=1):
            print("Eligible")
        else:
            print("Not Eligible")
else:
    print("Not Eligible")