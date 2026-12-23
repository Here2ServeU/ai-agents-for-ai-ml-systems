"""Follow one tool call from start to finish. The model asks. Your code acts."""
import json

STATUS = {"Luna": "ready for a home"}


def find_pet(name):
    return STATUS.get(name, "No pet has that name.")


question = "Is Luna ready for a home?"
request = '{"tool": "find_pet", "input": {"name": "Luna"}}'  # the model writes this. It's only text

print("1. you ask:      ", question)
print("2. model asks:   ", request)
call = json.loads(request)
result = {"find_pet": find_pet}[call["tool"]](**call["input"])
print("3. your code ran:", f"find_pet -> {result}")
print("4. model answers:", f"Yes, Luna is {result}.")
