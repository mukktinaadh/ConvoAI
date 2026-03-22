const chatForm = document.getElementById('chat-form');
const userInput = document.getElementById('user-input');
const chatWindow = document.getElementById('chat-window');
const debugToggle = document.getElementById('debug-toggle');

const sessionId = Math.random().toString(36).substring(2, 10);

// Global Toggle listener binding debug views instantly
debugToggle.addEventListener('change', () => {
    const debugPanels = document.querySelectorAll('.debug-info');
    debugPanels.forEach(p => {
        if (debugToggle.checked) {
            p.classList.add('visible');
        } else {
            p.classList.remove('visible');
        }
    });
    scrollToBottom();
});

function scrollToBottom() {
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

// V3 Export Utilities Native Executions Resolving Blob Data
document.getElementById('export-btn').addEventListener('click', () => {
    let exportText = "# ConvoAI Session Log\\n\\n";
    const messages = document.querySelectorAll('.message-wrapper');
    if (messages.length === 0) {
        alert("No interaction history mapped natively currently globally smoothly safely cleanly.");
        return;
    }

    messages.forEach(wrapper => {
        const isBot = wrapper.querySelector('.bot-message');
        const role = isBot ? "ConvoAI" : "User";
        const contentElement = wrapper.querySelector('.message p, .message div');
        const content = contentElement ? contentElement.innerText : "";

        exportText += `**${role}**: ${content}\\n\\n`;
    });

    const blob = new Blob([exportText], { type: "text/markdown" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "convoai_session_export.md";
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
});

function appendMessage(sender, text, metadata = null) {
    const wrapperDiv = document.createElement('div');
    wrapperDiv.classList.add('message-wrapper', sender);

    const messageDiv = document.createElement('div');
    messageDiv.classList.add('message');

    if (sender === 'user') {
        messageDiv.classList.add('user-message');
    } else {
        messageDiv.classList.add('bot-message');
    }

    // Applying native Marked.js variables parsing LLM outputs securely and mapping formatting perfectly internally
    if (sender === 'bot') {
        const textWrapper = document.createElement('div');
        textWrapper.innerHTML = marked.parse(text);
        messageDiv.appendChild(textWrapper);
    } else {
        const paragraph = document.createElement('p');
        paragraph.textContent = text;
        messageDiv.appendChild(paragraph);
    }

    wrapperDiv.appendChild(messageDiv);

    // Process backend inference properties appending Debug Badge arrays
    if (metadata && metadata.intent) {
        const debugDiv = document.createElement('div');
        debugDiv.classList.add('debug-info');
        if (debugToggle.checked) {
            debugDiv.classList.add('visible');
        }

        const sourceColor = metadata.source === 'LLM' ? 'tag-llm' : 'tag-ml';

        debugDiv.innerHTML = `
            <span>Intent: <span class="debug-tag">${metadata.intent}</span></span>
            <span>Conf: <span class="debug-tag">${(metadata.confidence * 100).toFixed(1)}%</span></span>
            <span>Src: <span class="debug-tag ${sourceColor}">${metadata.source}</span></span>
        `;

        wrapperDiv.appendChild(debugDiv);
    }

    chatWindow.appendChild(wrapperDiv);
    scrollToBottom();
}

function showTypingIndicator() {
    const typingDiv = document.createElement('div');
    typingDiv.classList.add('typing-indicator');
    typingDiv.id = 'typing-indicator';

    for (let i = 0; i < 3; i++) {
        const dot = document.createElement('div');
        dot.classList.add('typing-dot');
        typingDiv.appendChild(dot);
    }

    chatWindow.appendChild(typingDiv);
    scrollToBottom();
}

function removeTypingIndicator() {
    const typingDiv = document.getElementById('typing-indicator');
    if (typingDiv) {
        typingDiv.remove();
    }
}

chatForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const text = userInput.value.trim();
    if (!text) return;

    // Display standard UI output locally
    appendMessage('user', text);
    userInput.value = '';

    // Generation states display simulated inference delays cleanly
    showTypingIndicator();

    try {
        const response = await fetch('http://localhost:8001/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                message: text,
                session_id: sessionId
            })
        });

        removeTypingIndicator();

        if (!response.ok) {
            throw new Error(`Execution Pipeline failed natively at API Gateway Status: ${response.status}`);
        }

        const data = await response.json();

        // Output intent mappings natively displaying JSON returns array
        console.log(`Pipeline Intent: ${data.intent} at Confidence: ${data.confidence.toFixed(2)} [Source Resolver System: ${data.source}]`);

        // Append mapped response with associated metadata context dictionary mapped into HTML strings
        appendMessage('bot', data.response, {
            intent: data.intent,
            confidence: data.confidence,
            source: data.source
        });

    } catch (error) {
        removeTypingIndicator();
        console.error('Chat Connection Error Pipeline Fault:', error);
        appendMessage('bot', "Oops! I encountered an error connecting to the hybrid backend framework runtime. Please verify FastAPI alongside local instances.");
    }
});
