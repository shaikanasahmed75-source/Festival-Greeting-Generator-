import json

# JSON file load karo
with open("intents.json", "r", encoding="utf-8") as file:
    intents = json.load(file)

print("======================================")
print(" Festival Greeting Generator")
print("======================================")
print("JSON File Loaded Successfully!\n")

print("Available Festivals:")

for intent in intents["intents"]:
    if intent["tag"] not in ["greeting", "goodbye"]:
        print("-", intent["tag"].title())

print("\nTraining Completed Successfully!")