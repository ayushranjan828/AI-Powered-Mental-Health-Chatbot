const API_BASE_URL = "http://127.0.0.1:8000";
const SESSION_ID = "frontend_user_session_999";

const chatMessages = document.getElementById("chat-messages");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const modeToggle = document.getElementById("mode-toggle");
const statusBadge = document.getElementById("status-badge");
const lblGeneral = document.getElementById("lbl-general");
const lblDoc = document.getElementById("lbl-doc");

// Toggle dynamic active styling classes on mode swap
modeToggle.addEventListener("change", () => {
    if (modeToggle.checked) {
        statusBadge.innerText = "Knowledge Base RAG Mode";
        lblDoc.classList.add("active");
        lblGeneral.classList.remove("active");
    } else {
        statusBadge.innerText = "General Chat Mode";
        lblGeneral.classList.add("active");
        lblDoc.classList.remove("active");
    }
});

function appendMessage(text, sender) {
    const row = document.createElement("div");
    row.classList.add("msg-row", sender);
    
    const bubble = document.createElement("div");
    bubble.classList.add("bubble");
    bubble.innerText = text;
    
    row.appendChild(bubble);
    chatMessages.appendChild(row);
    
    // Smooth container scrolling
    chatMessages.scrollTo({
        top: chatMessages.scrollHeight,
        behavior: 'smooth'
    });
}

// Renders fluid bouncing dots during API queries
function showTypingIndicator() {
    const row = document.createElement("div");
    row.classList.add("msg-row", "bot");
    
    const bubble = document.createElement("div");
    bubble.classList.add("bubble");
    bubble.innerHTML = `<div class="typing-dots"><span></span><span></span><span></span></div>`;
    
    row.appendChild(bubble);
    chatMessages.appendChild(row);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    return row;
}

async function handleSendMessage() {
    const queryText = userInput.value.trim();
    if (!queryText) return;

    appendMessage(queryText, "user");
    userInput.value = "";

    const endpoint = modeToggle.checked ? "/doc_chat" : "/chat";
    const targetUrl = `${API_BASE_URL}${endpoint}`;

    const typingBubble = showTypingIndicator();

    try {
        const response = await fetch(targetUrl, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ session_id: SESSION_ID, query: queryText })
        });

        typingBubble.remove();

        if (!response.ok) throw new Error("Server communication fault.");
        
        const data = await response.json();
        appendMessage(data.response, "bot");

    } catch (error) {
        typingBubble.remove();
        console.error(error);
        appendMessage("I ran into a connection glitch. Let's try sending that again.", "bot");
    }
}

sendBtn.addEventListener("click", handleSendMessage);
userInput.addEventListener("keypress", (e) => { if (e.key === "Enter") handleSendMessage(); });