topic = input("Enter topic: ").strip()
audience = input("Enter audience: ").strip()
tone = input("Enter tone: ").strip()

prompt = f"Explain {topic} to {audience} in a {tone} tone."

print("Prompt:", prompt)
print("Character count:", len(prompt))
print("Cleaned prompt:", prompt.strip())