
const chatBox = document.getElementById("chat-box");
const messageInput = document.getElementById("message-input");
const sendButton = document.getElementById("send-button");
const statusText = document.getElementById("status");

let sessionId = null;

// Display messages in the chat
function addMessage(message, sender) {
    const messageElement = document.createElement("div");

    messageElement.classList.add("message");

    if (sender === "user") {
        messageElement.classList.add("user-message");
    } else {
        messageElement.classList.add("bot-message");
    }

    messageElement.textContent = message;

    chatBox.appendChild(messageElement);
    chatBox.scrollTop = chatBox.scrollHeight;

    return messageElement;
}

// Send message to FastAPI
async function sendMessage() {
    const message = messageInput.value.trim();

    if (!message) {
        return;
    }

    addMessage(message, "user");

    messageInput.value = "";
    sendButton.disabled = true;
    statusText.textContent = "SmartChat is thinking...";

    const botMessage = addMessage("", "bot");

    try {
        const response = await fetch("/chat/stream", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message,
                session_id: sessionId
            })
        });

        if (!response.ok) {
            throw new Error("Unable to get a response from the server.");
        }

        sessionId = response.headers.get("X-Session-ID") || sessionId;

        const reader = response.body.getReader();
        const decoder = new TextDecoder();

        while (true) {
            const { value, done } = await reader.read();

            if (done) {
                break;
            }

            botMessage.textContent += decoder.decode(value, {
                stream: true
            });

            chatBox.scrollTop = chatBox.scrollHeight;
        }

        botMessage.textContent += decoder.decode();

        statusText.textContent = "Ready to chat";

    } catch (error) {
        botMessage.textContent = "Sorry! Something went wrong. Please try again.";
        statusText.textContent = "Connection error";
        console.error(error);

    } finally {
        sendButton.disabled = false;
        messageInput.focus();
    }
}

// Send button click
sendButton.addEventListener("click", sendMessage);

// Send message using Enter key
messageInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
})
