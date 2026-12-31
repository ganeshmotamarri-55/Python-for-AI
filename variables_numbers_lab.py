student_name = "Anu" #Name of the student
student_age = 21     #Age of the student
course_fee = 1500.0  #Course fee
is_enrolled = True   #Enrollment status
practice_score = 0   #Practice score

print(f"student_name: {student_name} and data type is {type(student_name)} ")
print(f"student_age: {student_age} and data type is {type(student_age)} ")
print(f"course_fee: {course_fee} and data type is {type(course_fee)} ")
print(f"is_enrolled: {is_enrolled} and data type is {type(is_enrolled)} ")
print(f"practice_score: {practice_score} and data type is {type(practice_score)} ")

old_score = practice_score
practice_score = practice_score + 10   # 0 + 10 = 10
practice_score = practice_score + 5    # 10 + 5 = 15
print("Old score:", old_score)         # Old score: 0
print("New score:", practice_score)    # New score: 15

print("Enrolled before:", is_enrolled) # True
is_enrolled = False
print("Enrolled now:", is_enrolled)    # False

# Changing a variable does not need a new name, because
# = makes the same name point to a new value.   