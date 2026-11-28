mark1= int(input("enter your first subject marks"))
mark2= int(input("enter your second subject marks"))
mark3= int(input("enter your third subject marks"))
mark4= int(input("enter your forth subject marks"))
mark5= int(input("enter your fifth subject marks"))
mark6= int(input("enter your sixth subject marks"))

total= mark1+mark2+mark3+mark4+mark5+mark6
percentage= total/600 
percentage= percentage*100
print("the percentage of a student is:", percentage)

if(percentage>=50):
    print("you are passed")
else:
    print("you are fail")
 