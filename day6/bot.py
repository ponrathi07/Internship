def get_reply(message: str) -> str:

    message = message.lower().strip()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you?"

    elif "name" in message:
        return "I am ChatMate, your friendly chatbot."

    elif "python" in message:
        return "Python is a popular programming language."

    elif "fastapi" in message:
        return "FastAPI is a Python framework used to build APIs."

    elif "bye" in message:
        return "Goodbye! Have a nice day."

    elif "help" in message:
        return "I can answer questions about Python and FastAPI."

    else:
        return "Sorry, I don't understand your message."