import json

try:
    with open("brain.json", "r") as file:
        memory = json.load(file)
except:
    memory = {}

def ai_brain(question):
    question = question.lower()

    if question in memory:
        return memory[question]

    if "hello" in question or "hi" in question:
        return "Hello! How are you?"
    elif "how are you" in question:
        return "I am great! Learning with Jason!"
    elif "your name" in question:
        return "My name is Jarvis!"
    elif "your owner name" in question:
        return "My owner name is Saif!"
    else:
    
        print("Jarvis: I don't know this. Teach me!")
        new_answer = input("What should I say? ")
        memory[question] = new_answer

        with open("brain.json", "w") as file:
            json.dump(memory, file)
        return "Thank you! I learned it!"

while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Bye! Nice to talk with you.")
        break
    print("Jarvis:", ai_brain(user))