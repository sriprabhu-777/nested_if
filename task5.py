Unit =int(input("Electricity Unit "))
Customer_type =(input("Residential / Commercial "))
total=0

if(Customer_type=="Residential"):
    if(Unit<=100):
     payment=Unit*5
    elif(Unit>101 and Unit<=300):
     payment=Unit*8
    else:
      payment=Unit*10
else:
    if(Unit<=100):
     payment=Unit*8
    elif(Unit>101 and Unit<=300):
     payment=Unit*10
    else:
      payment=Unit*12

if(payment>5000):
    subcharge=payment*5/100
    total=payment+subcharge
    print(f"{Customer_type}")
    print(f"{Unit}'s Consumed")
    print(f"{subcharge} Rupees")
    print(f"{total} Rupees")
else:
    print(f"{Customer_type}")
    print(f"{Unit}'s Consumed")
    print(f"{payment} Rupees")




