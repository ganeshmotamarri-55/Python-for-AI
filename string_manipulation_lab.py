first_name = "Ganesh"
last_name = "Motamarri"
age = 29
full_name = first_name + " " + last_name
print("Full_Name :", full_name) #full name with space in combination of first name and last name

print(f"Good Morning, {full_name} !")

print('-' * 30)

print(f"Good Morning, {full_name.lower()} !")
print('-' * 30)
print(f"Good Morning, {full_name.upper()} !")
print('-' * 30)
print(f"Good Morning, {full_name.capitalize()} !")
print('-' * 30)
print(f"Good Morning, {full_name.title()} !")

messy_name = "   Python Learner   "
price = "$19.99"
print(messy_name)
print(price)
print(messy_name.strip())
print(price.strip("$"))

```python
message = "I love Python programming with Python"
print(message.find("Python")) # returns the index of the first occurrence of "Python"
print(message.count("Python")) # returns the number of occurrences of "Python"
print(message.startswith("I")) # returns True if the string starts with "I"
print(message.endswith("Python")) # returns True if the string ends with "Python"

```python
new_message = message.replace("Python", "AI")

print(new_message) # replaces all occurrences of "Python" with "AI")

name = "Alice"
message_without_f = "Hello {name}"

print(message_without_f)
print(f"Hello {name}") # using f-string to include the value of the variable name in the string

Course = "It's Python"
course = 'It\'s Python'

print(Course)
print(course) # using escape character to include single quote in the string


raw_text = "   welcome to python programming with python   "
print(raw_text.strip())
print(raw_text.strip().title())
print(raw_text.strip().title().replace("Python", "AI") ) # using strip() to remove leading and trailing whitespace and title() to capitalize the first letter of each word