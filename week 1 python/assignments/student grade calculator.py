marks1= float(input("enter marks of subject 1 :"))
marks2= float(input("enter marks of subject 2:"))
marks3= float(input("enter marks of subject 3 :"))
average=(marks1 + marks2 + marks3) /3
print("average marks:",average)
if average >=90:
    print("grade A")
elif average >=75:
    print("grade B")
elif average >=60:
    print("grade C")
elif average >= 40:
    print("grade D")
else:
    print("fail")