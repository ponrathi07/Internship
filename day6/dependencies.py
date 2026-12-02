# Store chat history for each session
chat_sessions = {}

# Store student records
students_store = []

# Dependency for chat sessions
def get_chat_sessions():
    return chat_sessions


# Dependency for student records
def get_students_store():
    return students_store