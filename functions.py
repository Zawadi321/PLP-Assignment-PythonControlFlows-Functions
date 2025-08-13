#function to calculate discount
def calculate_discount (price, discount_percent):
        if discount_percent >= 20:
            discount_amount = price*(discount_percent/100)
            return discount_amount
        else:
              return price

#user input   
price=int(input("Enter the original price:"))
discount_percent=int(input("Enter the discount percent:"))

        
discount_amount=calculate_discount(price,discount_percent)
final_amount= price-discount_amount
        
# final price 
if  discount_percent >= 20:
      print("Final amount after discount is",final_amount)
else:
      print ("No discount. The amount is", price) 
