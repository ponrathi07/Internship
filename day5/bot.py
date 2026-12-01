
def get_reply(message):

    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you?"

    elif "name" in message:
        return "I am ChatMate, your friendly chatbot."

    elif "python" in message:
        return "Python is a popular programming language."

    elif "bye" in message:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand your message."
