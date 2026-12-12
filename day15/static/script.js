
// Create or restore the chat session ID
let sessionId = localStorage.getItem("studentai_session_id");

if (!sessionId) {
    sessionId = "studentai-" + Date.now();
    localStorage.setItem("studentai_session_id", sessionId);
}

// Display the selected section
function showSection(sectionId, button) {
    document.querySelectorAll(".panel").forEach(section => {
        section.classList.add("hidden");
    });

    document.getElementById(sectionId).classList.remove("hidden");

    document.querySelectorAll(".tab").forEach(tab => {
        tab.classList.remove("active");
    });

    button.classList.add("active");
}

// Display a chat message safely
function addMessage(role, message, sources = []) {
    const chatMessages = document.getElementById("chatMessages");

    const messageBox = document.createElement("div");
    messageBox.className = "message " + role;

    const messageText = document.createElement("div");
    messageText.textContent = message;
    messageBox.appendChild(messageText);

    if (sources.length > 0) {
        const sourceText = document.createElement("span");
        sourceText.className = "sources";
        sourceText.textContent = "Sources: " + sources.join(", ");
        messageBox.appendChild(sourceText);
    }

    chatMessages.appendChild(messageBox);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Send a question to StudentAI
async function sendMessage() {
    const questionInput = document.getElementById("question");
    const sendButton = document.getElementById("sendButton");
    const loading = document.getElementById("chatLoading");
    const errorBox = document.getElementById("chatError");

    const question = questionInput.value.trim();

    errorBox.classList.add("hidden");

    if (!question) {
        errorBox.textContent = "Please enter a question.";
        errorBox.classList.remove("hidden");
        return;
    }

    addMessage("user", question);
    questionInput.value = "";

    loading.classList.remove("hidden");
    sendButton.disabled = true;

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                session_id: sessionId,
                question: question
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Unable to get an answer.");
        }

        addMessage("assistant", data.answer, data.sources || []);

    } catch (error) {
        errorBox.textContent = error.message;
        errorBox.classList.remove("hidden");
    } finally {
        loading.classList.add("hidden");
        sendButton.disabled = false;
        questionInput.focus();
    }
}

// Start a new chat session
function clearChat() {
    sessionId = "studentai-" + Date.now();
    localStorage.setItem("studentai_session_id", sessionId);

    document.getElementById("chatMessages").innerHTML = "";

    addMessage(
        "assistant",
        "Hello! I am StudentAI. Ask me anything about your academic documents."
    );

    document.getElementById("chatError").classList.add("hidden");
}

// Predict mathematics score using the ML API
async function predictScore() {
    const readingScore = Number(document.getElementById("readingScore").value);
    const writingScore = Number(document.getElementById("writingScore").value);

    const loading = document.getElementById("predictionLoading");
    const resultBox = document.getElementById("predictionResult");
    const errorBox = document.getElementById("predictionError");

    resultBox.classList.add("hidden");
    errorBox.classList.add("hidden");

    const readingInput = document.getElementById("readingScore").value;
    const writingInput = document.getElementById("writingScore").value;

    if (
        readingInput === "" ||
        writingInput === "" ||
        !Number.isFinite(readingScore) ||
        !Number.isFinite(writingScore) ||
        readingScore < 0 ||
        readingScore > 100 ||
        writingScore < 0 ||
        writingScore > 100
    ) {
        errorBox.textContent = "Enter both scores between 0 and 100.";
        errorBox.classList.remove("hidden");
        return;
    }

    loading.classList.remove("hidden");

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                reading_score: readingScore,
                writing_score: writingScore
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Prediction failed.");
        }

        resultBox.textContent =
            "Predicted Mathematics Score: " +
            data.predicted_math_score + " / 100";

        resultBox.classList.remove("hidden");

    } catch (error) {
        errorBox.textContent = error.message;
        errorBox.classList.remove("hidden");
    } finally {
        loading.classList.add("hidden");
    }
}

// Load saved chat history
async function loadHistory() {
    const input = document.getElementById("historySession");
    const historyMessages = document.getElementById("historyMessages");
    const errorBox = document.getElementById("historyError");

    const selectedSession = input.value.trim() || sessionId;

    input.value = selectedSession;
    errorBox.classList.add("hidden");
    historyMessages.textContent = "Loading history...";

    try {
        const response = await fetch(
            "/history/" + encodeURIComponent(selectedSession)
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Unable to load history.");
        }

        historyMessages.innerHTML = "";

        if (data.history.length === 0) {
            historyMessages.textContent = "No chat history found.";
            return;
        }

        data.history.forEach(item => {
            const box = document.createElement("div");
            box.className = "history-item";

            const role = document.createElement("strong");
            role.textContent = item.role;

            const message = document.createElement("p");
            message.textContent = item.message;

            const date = document.createElement("small");
            date.textContent = item.created_at;

            box.appendChild(role);
            box.appendChild(message);
            box.appendChild(date);

            historyMessages.appendChild(box);
        });

    } catch (error) {
        historyMessages.textContent = "";
        errorBox.textContent = error.message;
        errorBox.classList.remove("hidden");
    }
}

// Delete history for the selected session
async function deleteHistory() {
    const input = document.getElementById("historySession");
    const historyMessages = document.getElementById("historyMessages");
    const errorBox = document.getElementById("historyError");

    const selectedSession = input.value.trim() || sessionId;

    if (!selectedSession) {
        errorBox.textContent = "Please enter a session ID.";
        errorBox.classList.remove("hidden");
        return;
    }

    errorBox.classList.add("hidden");

    try {
        const response = await fetch(
            "/history/" + encodeURIComponent(selectedSession),
            { method: "DELETE" }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Unable to delete history.");
        }

        historyMessages.textContent = data.message;

    } catch (error) {
        errorBox.textContent = error.message;
        errorBox.classList.remove("hidden");
    }
}

// Press Enter to send a chat message
document.getElementById("question").addEventListener("keydown", function(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
});
