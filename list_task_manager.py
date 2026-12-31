tasks = ["Install Python", "Create venv", "Learn lists", "Practice Python"]
print(tasks[0])
print(tasks[-1])
print(tasks[0:2])
print(tasks[1:])

tasks[0]="Verify Python installation"

tasks.append("Submit assignment")
tasks[2] = "Review notes"
removed_task=tasks.pop( tasks.index("Create venv"))
print(removed_task)
print(tasks)
print(len(tasks))
print("Learn lists" in tasks)
print(tasks.index("Verify Python installation"))
tasks.append("Submit assignment")
print(tasks.count("Submit assignment"))

scores = [78, 92, 65, 92, 88, 71]

print(scores.count(92))
scores.sort()
print(scores)
scores.sort(reverse=True)
print(scores)
scores.reverse()
print(scores)
scores_copy  = scores.copy()
scores_copy.append(100)
print(scores_copy )