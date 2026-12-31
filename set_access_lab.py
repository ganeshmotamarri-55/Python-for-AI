empty_braces = {}

empty_set = set()
print(empty_braces)
print(empty_set)

signup_users = ["alice", "bob", "alice", "charlie", "bob", "diana"]
print(len(signup_users))
unique_users=set(signup_users)
print(unique_users)
print(len(unique_users))

unique_users.add("eric")
print(unique_users)
unique_users.remove("Ganesh")
print(unique_users)
unique_users.discard("diana")
print(unique_users)


allowed_users = {"alice", "bob", "charlie"}

username = input("Enter your username :")

if username in allowed_users :
    print("access granted!")
else :
    print("you're not a allowed user")

numbers = {3, 1, 4, 1, 5}
print(numbers,type(numbers))
numbers_list = [3, 1, 4, 1, 5]
print(numbers_list,type(numbers_list))
