// static/script.js
document.addEventListener('DOMContentLoaded', () => {
    const chatContainer = document.getElementById('chat-container');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const clearBtn = document.getElementById('clear-btn');
    const suggestedBtns = document.getElementById('suggested-btns');

    // Sample suggested questions
    const suggestedQuestions = [
        "What is Artificial Intelligence?",
        "What is the difference between AI and ML?",
        "How do I start a career in AI?",
        "What is Deep Learning?",
        "What Python libraries are used in AI?"
    ];

    suggestedQuestions.forEach(q => {
        const btn = document.createElement('button');
        btn.className = 'suggested-btn';
        btn.textContent = q;
        btn.onclick = () => sendMessage(q);
        suggestedBtns.appendChild(btn);
    });

    function addMessage(text, isUser) {
        const msgDiv = document.createElement('div');
        msgDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;
        
        const time = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
        
        msgDiv.innerHTML = `
            ${text}
            <div class="timestamp">${time}</div>
        `;
        chatContainer.appendChild(msgDiv);
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }

    function showTypingIndicator() {
        const typingDiv = document.createElement('div');
        typingDiv.id = 'typing-indicator';
        typingDiv.className = 'message bot-message typing';
        typingDiv.innerHTML = `
            <div class="dot"></div>
            <div class="dot"></div>
            <div class="dot"></div>
        `;
        chatContainer.appendChild(typingDiv);
        chatContainer.scrollTop = chatContainer.scrollHeight;
        return typingDiv;
    }

    async function sendMessage(message = null) {
        const text = message || userInput.value.trim();
        if (!text) return;

        addMessage(text, true);
        userInput.value = '';

        const typingIndicator = showTypingIndicator();

        try {
            const response = await fetch('/get_response', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: text })
            });
            
            const data = await response.json();
            
            // Remove typing indicator
            typingIndicator.remove();
            
            addMessage(data.response, false);
        } catch (error) {
            typingIndicator.remove();
            addMessage("Sorry, I'm having trouble connecting. Please try again.", false);
        }
    }

    sendBtn.addEventListener('click', () => sendMessage());
    
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendMessage();
    });

    clearBtn.addEventListener('click', () => {
        chatContainer.innerHTML = '';
        addMessage("👋 Hello! I'm your CodeAlpha AI FAQ assistant. How can I help you today?", false);
    });

    // Initial greeting
    setTimeout(() => {
        addMessage("👋 Hello! I'm your CodeAlpha AI FAQ assistant. How can I help you today?", false);
    }, 600);
});