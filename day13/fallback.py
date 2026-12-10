
def get_fallback_reply(message):

    message = message.lower().strip()

    if any(word in message for word in ["hello", "hi", "hey"]):
        return "Hello! Welcome to SmartChat. How can I help you?"

    elif "python" in message:
        return "Python is a popular programming language used in AI, machine learning, and web development."

    elif "your name" in message:
        return "I am SmartChat, your AI chatbot assistant."

    elif "how are you" in message:
        return "I am doing well! Thank you for asking."

    elif "thank" in message:
        return "You're welcome! I am happy to help."

    elif any(word in message for word in ["bye", "goodbye"]):
        return "Goodbye! Have a nice day."

    elif "help" in message:
        return "Sure! Please tell me what you need help with."

    else:
        return "I am currently using basic fallback mode. Please configure the Gemini API key for intelligent AI responses."
