prompts = ["Summarize notes", "Translate text", "Answer question"]

prompts.append("Classify feedback")               # add at the end
prompts[0] = "URGENT: Check safety report"  # add at the front
prompts.insert(0, "URGENT: Check safety report" )
print(prompts) # add at the front
print(prompts)

while len(prompts) > 0:                # repeat until empty
    current_prompt = prompts.pop(0)    # take the first one
    print("Processed:", current_prompt)
    print("Remaining:", prompts)

# Test a new empty queue
empty_queue = []
if len(empty_queue) > 0:
    print(empty_queue.pop(0))
else:
    print("Empty queue: nothing to process")