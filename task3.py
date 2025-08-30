correctpin =1234
Balance_amount=5000
pin =int(input("Enter the Pin = "))
if(pin==correctpin):
    withdraw_amount=(input("Enter withdrawal amount multiplies of 100 (yes/no) = "))
    if(withdraw_amount=="yes"):
        if(Balance_amount>=100): 
            enteramount=int(input("Enter amount *100 = "))
            if(enteramount*100<=Balance_amount):
             print(f"Amount Dddited {enteramount*100} and your balance is  {Balance_amount-(enteramount*100)}")
            else:
               print("Insufficient Balance")
        else:
           print("Insufficient Balance")
    else:
       print("Enter amount in multiples of 100")
else:
   print("Invalid pin")