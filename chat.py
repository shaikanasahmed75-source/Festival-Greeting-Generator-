import json
import random

# JSON file load karo
with open("intents.json", "r", encoding="utf-8") as file:
    intents = json.load(file)

# User ke message ka response dene wala function
def get_response(user_input):

    user_input = user_input.lower()

    for intent in intents["intents"]:

        for pattern in intent["patterns"]:

            if pattern.lower() in user_input:
                return random.choice(intent["responses"])

    return "Sorry! I don't have a greeting for that festival."

# Sirf chat.py direct run hone par ye code chalega
if __name__ == "__main__":

    print("======================================")
    print("Festival Greeting Generator Started!")
    print("Type 'quit' to exit.")
    print("======================================\n")

    while True:

        message = input("You : ")

        if message.lower() == "quit":
            print("Bot : Goodbye! Happy Celebrations!")
            break

        response = get_response(message)

        print("Bot :", response)