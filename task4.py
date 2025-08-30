purchase_amount =int(input("Enter purchase amount= "))
membership=(input("membership (Gold/Silver/None= )"))


if(purchase_amount<1000):
       print("No distance")
else:  
       if(purchase_amount>=5000):
          if(membership=="Gold"):
           discount=purchase_amount*30/100
          elif(membership=="Silver"):
           discount=purchase_amount*20/100
          else:
           discount=purchase_amount*10/100
       else:
         if(membership=="Gold"):
          discount=purchase_amount*20/100
         elif(membership=="Silver"):
          discount=purchase_amount*10/100 
         else:
          discount=purchase_amount*5/100

final_price =purchase_amount-discount
print(f"Original Price: {purchase_amount}")
print(f"Discount Given: {discount}")
print(f"Final Price: {final_price}")