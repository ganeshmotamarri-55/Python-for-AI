def calculate_price():
    price = 100
    tax = price * 0.1
    print("Total:", price + tax)   # Total: 110.0

calculate_price()
# print(price)  -> NameError: price exists only inside the function

counter = 0

def increase_counter():
    global counter
    counter += 1

increase_counter()
increase_counter()
print(counter)   

def add_to_total(current_total, amount):
    return current_total + amount

total = add_to_total(0, 10)
total = add_to_total(total, 20)
print(total)   # 30

message = "Global message"

def show_message():
    message = "Local message"
    print(message)

show_message()   # Local message
print(message)   # Global message