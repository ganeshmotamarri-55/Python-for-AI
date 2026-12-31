student={
    "name" : "Ganesh",
    "age"  :"30",
    "city" :"Hyderabad",
    "course":"Python"
}

print(student["course"]) # Code will fail if key doesn't exist
print(student.get("github","Not provided")) #if doesn't exist it will print default value
print(student)
student["github"] = "www.github.com/samplerepo"
print(student)
student["github"] = "www.github.com/samplerepo1"
print(student)
student.pop("github")
print(student)
student.update({"name": "Ram", "age": 31})
print(student)

print(student.keys())
print(student.values())
print(student.items())
print("name" in student.keys())

bad_dict = {("1", "2"): ["v1","v2"]}
print(bad_dict)

person = {"name": "Alice"}
#print(person["age"])
print(person.get("age"))