print("="*15,"ATM ACCESS","="*15)
ATM_PIN="9866"
Entered_pin = input("Enter your ATM PIN: ")

if Entered_pin == ATM_PIN:
    print("Access granted. You can proceed with your transactions.")
else:  
    print("Access denied. Incorrect PIN. Please try again.")

print("="*15,"Weather app","="*15)

Current_temp = float(input("Enter current temperature in Celsius :"))
if Current_temp < 0 :
    print("Snow storm warning! Stay indoors and stay warm.")
else :
    print("Weather is clear. Enjoy your day!")

print("=" * 15, "Game", "=" * 15)

initial_health = 100
health = initial_health
total_killed = 0

for i in range(1, 6):
    print(f"Round {i}:")
    killed = int(input("Enter number of enemies killed: "))
    damage_percentage = float(input("Enter damage percentage taken: "))

    total_killed += killed
    health -= damage_percentage / 100 * initial_health

    if health <= 0:
        print("Game Over! You have been defeated.")
        break
    print(f"Your current health is {health}.")
else:
    print("You survived all 5 rounds!")

print(f"Total enemies killed: {total_killed}")

#Part 2 — Build a decision map

User_Name = input("Enter User Name: ")
Password = input("Enter Password: ")
is_active = True
#Maximum_wrong_attempts = 3

if User_Name == "admin" and Password =="admin" and is_active:
    print("Access granted. Welcome, admin!")
elif User_Name == "admin" and Password !="admin" and is_active:
    print("Access denied. Password Incorrect.")
    Maximum_wrong_attempts -= 1
    if Maximum_wrong_attempts == 0:
        print("Maximum wrong attempts reached. Account locked.")
elif User_Name == "admin" and Password =="admin" and not is_active:
    print("Access denied. Your account is inactive.") 

#Part 2 — Build a decision map ---2nd method

is_active = True
Maximum_wrong_attempts = 3

for i in range(3):
    User_Name = input("Enter User Name: ")
    Password = input("Enter Password: ")
    if User_Name == "admin" and Password == "admin" and is_active:
        print("Access granted. Welcome, admin!")
        break
    elif User_Name == "admin" and Password != "admin" and is_active:
        print("Access denied. Password Incorrect.")
        Maximum_wrong_attempts -= 1
        if Maximum_wrong_attempts == 0:
            print("Maximum wrong attempts reached. Account locked.")
            break
    elif User_Name == "admin" and Password == "admin" and not is_active:
        print("Access denied. Your account is inactive.")
        break
    else:
        print("Invalid credentials. Please try again.")


service_active = True
question = input("Please enter your Question : ")
max_characters = 80
parsed_question = question.strip()

if  "what is ai" in parsed_question.lower() and len(parsed_question) <= max_characters :
    print("It is just an human built artificial intelligence")
elif "explain python" in parsed_question.lower() and len(parsed_question) <= max_characters :
    print("Python is an programming language ....")
elif "" == parsed_question :
    print("service unavailable")
elif len(parsed_question) > max_characters :
   print("question too long") 
elif  len(parsed_question) <= max_characters and service_active :
    print("acceptable question")
else :
    print("I cannot answer your question")