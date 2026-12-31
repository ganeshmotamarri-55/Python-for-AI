def greet_alice():
    print("Hello, Alice!")

greet_alice()

def greet(name):
    print(f"Hi! {name}")

greet("Ganesh")
greet("Teja")
greet("Mahesh")

def multiply(number):
    print(number * 2)

def addition(number1,number2):
    return number1 + number2

print(addition(1,2))
print(addition(5,19))

def division(number1,number2):
    return number1/number2

division(4,2)

def build_ai_request(prompt, model, temperature=0.7):
    if temperature >= 24 :
        print("it's too hot")
    else :
        print("Normal temperature")
    print(f"Model name : {model} , prompt : {prompt} ,temperature : {temperature}")

build_ai_request("Hello Ai","demo-model",24)

build_ai_request(model="demo-model",temperature=50,prompt="Hello")


def calculate_total(price, tax_rate, discount):
    valid_check = price > 0 and tax_rate >= 0 and 0 <= discount <= 100
    if valid_check:
        discount_amount = price * discount / 100
        discounted_price = price - discount_amount
        tax = discounted_price * tax_rate / 100
        total = discounted_price + tax
        print(f"Total fare is: {total:.2f}")
    else:
        print("Please send valid details")

calculate_total(100, 10, 20)    # Total fare is: 88.00
calculate_total(-10, 0.08, 10)     # Please send valid details