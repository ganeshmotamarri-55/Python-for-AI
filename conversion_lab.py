quantity = "4"
price = "25.5"
customer_id = 102
print(f"Quantity_type : {type(quantity)}")
print(f"price_type : {type(price)}")
print(f"customer_id_type : {type(customer_id)}")
new_quantity = int(quantity)
new_price = float(price)
customer_id = str(customer_id)
print(f"Quantity_type : {type(new_quantity)}")
print(f"price_type : {type(new_price)}")
print(f"customer_id_type : {type(customer_id)}")
print(f"total {new_quantity * new_price}")

a = 5 + 2.5
b = int("25") + 5
c = float("12.5")
d = int(12.5)
e = str(25)

print("Addition:", a, type(a))
print("Integer addition:", b, type(b))
print("Float conversion:", c, type(c))
print("Integer conversion:", d, type(d))
print("String conversion:", e, type(e))

print(bool(0))        # False
print(bool(1))        # True
print(bool(""))       # False
print(bool("False"))  # True

# print(int("hello"))  # ValueError
print(int("25"))

# print(int("12.5"))   # ValueError
print(float("12.5"))


correct_answers = "18"
total_answers = "20"
threshold = "0.8"

correct = int(correct_answers)
total = int(total_answers)
threshold = float(threshold)

accuracy = correct / total
meets_threshold = accuracy >= threshold

print("Accuracy:", accuracy * 100, "%")
print("Meets threshold:", meets_threshold)