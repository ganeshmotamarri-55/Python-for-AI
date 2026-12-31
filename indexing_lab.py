text = "PYTHON"
#Part 1 — Build an index map
for i in range(0,len(text),1):
    print(f"index : {i} and character : {text[i]}")
for i in range(-1,-len(text)-1,-1):
    print(f"index : {i} and character : {text[i]}")

#Part 2 — Extract text using slices
print(f"First three characters: {text[0:3]}")
print(f"Last three characters: {text[-3:]}")
print(text[0:2])
print(text[2:6])
print(text[0:6:2])
print(text[::-1])
print("Part 3 — Debug indexing mistakes")
text = "AI"
#print(text[2])
print(text[0:2])
print(text[0:12])
print("Part 4 — Extract a structured identifier")
request_id = "AI-2026-0042"
print("Course :", request_id[0:request_id.find("-")])
print("year :",request_id[request_id.find("-")+1:request_id.rfind("-")])
print("serial  :",request_id[request_id.rfind("-")+1::1])


print("Part 5 — AI prompt preview")
prompt = input("Enter your prompt: ")
print("first 10 chars :", prompt[0:10])
print("last 6 characters :", prompt[-6:])