
const questionInput = document.getElementById("question");
const askButton = document.getElementById("askButton");
const loading = document.getElementById("loading");
const resultSection = document.getElementById("result");


async function askQuestion() {

    const question = questionInput.value.trim();

    if (!question) {
        alert("Please enter a question.");
        return;
    }

    askButton.disabled = true;
    loading.classList.remove("hidden");
    resultSection.classList.add("hidden");

    try {

        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Unable to get an answer.");
        }

        document.getElementById("answer").textContent = data.answer;

        document.getElementById("category").textContent =
            data.category;

        const sourceList = document.getElementById("sourceList");

        sourceList.innerHTML = "";

        if (data.sources.length > 0) {

            data.sources.forEach(source => {

                const item = document.createElement("li");

                item.textContent = source;

                sourceList.appendChild(item);

            });

        } else {

            const item = document.createElement("li");

            item.textContent = "No matching source found.";

            sourceList.appendChild(item);

        }

        resultSection.classList.remove("hidden");

    } catch (error) {

        alert(error.message);

    } finally {

        loading.classList.add("hidden");
        askButton.disabled = false;

    }
}


async function uploadDocument() {

    const fileInput = document.getElementById("documentFile");

    const message = document.getElementById("uploadMessage");

    const file = fileInput.files[0];

    if (!file) {
        message.textContent = "Please select a document.";
        return;
    }

    const formData = new FormData();

    formData.append("file", file);

    message.textContent = "Uploading document...";

    try {

        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Upload failed.");
        }

        message.textContent = data.message;

        fileInput.value = "";

        await loadDocuments();

    } catch (error) {

        message.textContent = error.message;

    }
}


async function loadDocuments() {

    const documentList = document.getElementById("documentList");

    try {

        const response = await fetch("/documents");

        const data = await response.json();

        if (!response.ok) {
            throw new Error("Unable to load documents.");
        }

        documentList.innerHTML = "";

        if (data.documents.length === 0) {

            const item = document.createElement("li");

            item.textContent = "No documents uploaded.";

            documentList.appendChild(item);

            return;

        }

        data.documents.forEach(filename => {

            const item = document.createElement("li");

            const name = document.createElement("span");

            name.textContent = filename + " ";

            const deleteButton = document.createElement("button");

            deleteButton.textContent = "Delete";

            deleteButton.style.marginLeft = "10px";

            deleteButton.style.padding = "6px 12px";

            deleteButton.style.marginTop = "5px";

            deleteButton.onclick = () => deleteDocument(filename);

            item.appendChild(name);

            item.appendChild(deleteButton);

            documentList.appendChild(item);

        });

    } catch (error) {

        documentList.textContent = error.message;

    }
}


async function deleteDocument(filename) {

    const confirmed = confirm(
        `Are you sure you want to delete ${filename}?`
    );

    if (!confirmed) {
        return;
    }

    try {

        const response = await fetch(
            `/documents/${encodeURIComponent(filename)}`,
            {
                method: "DELETE"
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Delete failed.");
        }

        alert(data.message);

        await loadDocuments();

    } catch (error) {

        alert(error.message);

    }
}


document.addEventListener("DOMContentLoaded", () => {

    loadDocuments();

});
