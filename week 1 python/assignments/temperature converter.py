def celsius_to_fahrenheit(c):
    f=(c*9/5)+32
    return f 

def fahrenheit_to_celsius(f):
    c=(f-32)*5/9
    return c 

temp = float(input("enter temperature:"))
print("1. celsius to fahrenheit")
print("2. fahrenheit to celsius")

choice= int(input("enter your choice:"))

if choice==1:
    print("fahrenheit:",celsius_to_fahrenheit(temp))
elif choice==2:
    print("celsius:",fahrenheit_to_celsius(temp))
else:
    print("invalid choice")    