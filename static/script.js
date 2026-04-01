const chatWindow = document.getElementById("chatWindow");
const userInput  = document.getElementById("userInput");
const sendBtn    = document.getElementById("sendBtn");

let messageHistory = [];

function appendMessage(role, text) {
  const isUser = role === "user";
  const div = document.createElement("div");
  div.className = `message ${isUser ? "user-message" : "ai-message"}`;

  const avatar = document.createElement("div");
  avatar.className = "avatar";
  avatar.textContent = isUser ? "YOU" : "AI";

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.innerHTML = text.replace(/\n/g, "<br/>");

  div.appendChild(avatar);
  div.appendChild(bubble);
  chatWindow.appendChild(div);
  chatWindow.scrollTop = chatWindow.scrollHeight;
  return bubble;
}

function showTyping() {
  const div = document.createElement("div");
  div.className = "message ai-message";
  div.id = "typing-indicator";

  const avatar = document.createElement("div");
  avatar.className = "avatar";
  avatar.textContent = "AI";

  const bubble = document.createElement("div");
  bubble.className = "bubble typing";
  bubble.textContent = "Thinking...";

  div.appendChild(avatar);
  div.appendChild(bubble);
  chatWindow.appendChild(div);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

function removeTyping() {
  const el = document.getElementById("typing-indicator");
  if (el) el.remove();
}

async function sendMessage() {
  const text = userInput.value.trim();
  if (!text) return;

  // Add user message to UI and history
  appendMessage("user", text);
  messageHistory.push({ role: "user", content: text });
  userInput.value = "";
  userInput.style.height = "auto";

  sendBtn.disabled = true;
  showTyping();

  try {
    const res = await fetch("/api/debate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        topic: TOPIC,
        stance: STANCE,
        messages: messageHistory
      })
    });

    const data = await res.json();
    removeTyping();

    const reply = data.reply || "Sorry, I couldn't respond.";
    appendMessage("assistant", reply);
    messageHistory.push({ role: "assistant", content: reply });
  } catch (err) {
    removeTyping();
    appendMessage("assistant", "⚠️ Error connecting to GroQ Check your API key.");
  }

  sendBtn.disabled = false;
  userInput.focus();
}

// Send on Enter (Shift+Enter = new line)
userInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

// Auto-resize textarea
userInput.addEventListener("input", () => {
  userInput.style.height = "auto";
  userInput.style.height = userInput.scrollHeight + "px";
});