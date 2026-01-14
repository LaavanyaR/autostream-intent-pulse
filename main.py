from engine import process_message, memory

print("AutoStream Intent Pulse Agent is running 🚀\n")

while True:
    user_input = input("User: ")
    response = process_message(user_input)
    print("Agent:", response)

    # Collect details interactively
    if "name" in response.lower():
        memory.name = input("Name: ")

    elif "email" in response.lower():
        memory.email = input("Email: ")

    elif "platform" in response.lower():
        memory.platform = input("Platform: ")
