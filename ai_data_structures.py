prompts = ["Summarize", "Translate", "Summarize"]
model = {"name": "demo-model", "ready": True}
box = (100, 50, 300, 200)
tags = {"python", "ai"}

print(prompts[0])
print(model["name"])
print(box)

prompts.append("Introduce")
print(prompts)