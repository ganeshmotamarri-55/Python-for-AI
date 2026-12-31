first_name = "Anu"
last_name = "Rao"
course = "Python for AI"

full_name = first_name + " " + last_name
#Combine the names with a space, display the full name and its 
# length using len(), and build a labelled course report. Print a separator using string repetition. Check that 
# comparisons return a Boolean using type().
print(f"Full name: {full_name}")
print(f"Length of full name: {len(full_name)}")
course_report = f"Course: {course}, Student: {full_name}"
print(course_report)
print("-" * 50)
print(f"Is the course report a string? {type(course_report) == str}")