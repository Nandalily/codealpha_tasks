def chatbot_reply(user_input):
    user_input = user_input.lower()   # normalize input

    if "hello" in user_input or "hi" in user_input:
        return "Hi! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm fine, thanks for asking!"
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I didn’t understand that."

# Main chat loop
print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_message = input("You: ")

    reply = chatbot_reply(user_message)
    print("Chatbot:", reply)

    if "bye" in user_message.lower():
        break
