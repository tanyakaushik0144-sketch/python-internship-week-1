correct_pin = 1234
balance = 5000
def check_balance():
    print("your current balance is:", balance)
def deposit():
    global balance
    amount=float(input("enter your amount to deposit:"))
    balance = balance + amount
    print("money deposited succesfully!")
    print("updated balance:",balance)
def withdraw():
  global balance
  amount= float(input("enter amount to withdraw:"))
  if amount <= balance:
    balance= balance- amount
    print("please collect your cash!")
    print("remaining balance:", balance)
  else:
    print("insufficient balance!")
    # pin login
pin = int(input("enter your ATM PIN"))
if pin == correct_pin:
   print("login successful!")
   while True:


    print("\n----ATM MENU----")
    print("1.Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4.Exit")
    choice= int(input("enter your choice:"))
    if choice ==1:
        check_balance()
    elif choice == 2:
        deposit()
    elif choice ==3:
        withdraw()
    elif choice ==4:
        print("thankyou for using ATM!")
    else:
         ("invalid choice")
        
else:
    print("incorrect PIN!")