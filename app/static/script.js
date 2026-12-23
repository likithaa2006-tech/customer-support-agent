
const chatMessages = document.getElementById("chatMessages");
const questionInput = document.getElementById("questionInput");
const orderIdInput = document.getElementById("orderIdInput");
const sendButton = document.getElementById("sendButton");

function addMessage(message, sender) {
    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message", sender);
    messageDiv.textContent = message;

    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function sendMessage() {
    const question = questionInput.value.trim();
    const orderId = orderIdInput.value.trim();

    if (!question) {
        alert("Please enter your question.");
        return;
    }

    addMessage(question, "user");
    questionInput.value = "";
    sendButton.disabled = true;
    sendButton.textContent = "Sending...";

    try {
        const requestData = {
            question: question,
            order_id: orderId ? Number(orderId) : null
        };

        const response = await fetch("/support/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(requestData)
        });

        if (!response.ok) {
            throw new Error("Server error: " + response.status);
        }

        const data = await response.json();

        let answer = data.answer;

        if (data.escalated) {
            answer += "\n\nYour request needs human support.";
        }

        addMessage(answer, "bot");

    } catch (error) {
        addMessage(
            "Sorry, something went wrong. Please try again.",
            "bot"
        );
        console.error(error);
    } finally {
        sendButton.disabled = false;
        sendButton.textContent = "Send";
        questionInput.focus();
    }
}

sendButton.addEventListener("click", sendMessage);

questionInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});
