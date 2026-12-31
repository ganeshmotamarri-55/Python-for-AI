model = {"name": "demo-model", "temperature": 0.7, "status": "ready", "version": 1}

print(model.get("name"))
model.update({"temperature":"0.3"})
print(model)
model["max_tokens"]="100"
print(model)
removed_Version=model.pop("name")
print(removed_Version)