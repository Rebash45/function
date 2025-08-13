#define function
def calculate_discount(price, discount_percent):
 #condition of function
 if discount_percent >= 20:
    return f"{price * discount_percent / 100} - Special Discount Applied"
 else:
    return f"{price}"
#prompt price and discount percent
price=input("Enter the original price of the item: ")

discount_percent=input("Enter the discount percentage: ")
#result
print(calculate_discount(float(price), float(discount_percent)))


