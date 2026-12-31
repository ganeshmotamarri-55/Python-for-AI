product = input("Enter product name: ")
Unit_price = float(input("Enter each unit price :"))
Quantity = int(input("Enter quantity purchased: "))
Discount = float(input("Enter discount percentage: "))
subtotal = Unit_price * Quantity
Payable = Unit_price * Quantity * (1 - Discount / 100)
valid_check = Unit_price >= 0 and Quantity >= 0 and Discount >= 0
print("="*10,"Bill Summary","="*10)

if valid_check:
    print(f"Product purchased : {product}")
    print(f"Subtotal : {subtotal}")
    print(f"discount total : {(Unit_price * Quantity * Discount / 100)}")
    print(f"Payable amount : {Payable}")
else:
    print("Invalid input. Please enter positive values for unit price, quantity, and discount.")