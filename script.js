const notificationSound = document.getElementById("notificationSound");

function addMessage(msg, cls) {
    const messagesDiv = document.getElementById('chatbox');
    const bubble = document.createElement('div');
    bubble.textContent = msg;
    bubble.className = `message ${cls}`;
    messagesDiv.appendChild(bubble);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

// Send user-typed message
function sendMessage() {
    const input = document.getElementById('messageInput');
    const msg = input.value.trim();
    if (msg === "") return;

    addMessage(msg, "user");
    input.value = "";

    fetch("/get", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: msg })
    })
    .then(res => res.json())
    .then(data => {
        addMessage(data.reply, "bot");
        notificationSound.play();
    })
    .catch(err => {
        console.error(err);
        addMessage("Sorry, something went wrong!", "bot");
    });
}

// Send FAQ button message
function sendFAQ(faqKey) {
    const faqMessages = {
        "admission": "Tell me about admissions.",
        "courses": "What courses are offered?",
        "hostel": "Tell me about hostel facilities.",
        "placement": "How is placement?",
        "contact": "Give me contact details."
    };
    const msg = faqMessages[faqKey];
    addMessage(msg, "user");

    fetch("/get", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: faqKey })
    })
    .then(res => res.json())
    .then(data => {
        addMessage(data.reply, "bot");
        notificationSound.play();
    });
}

// Press Enter to send
document.getElementById("messageInput").addEventListener("keypress", function(e) {
    if (e.key === "Enter") sendMessage();
});
