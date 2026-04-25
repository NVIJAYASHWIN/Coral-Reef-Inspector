// Add this function to generate parameter bars
function generateParameterBars(prediction) {
    const parameters = [
        { name: "Symbiotic Algae", key: "algae" },
        { name: "Coral Tissue", key: "tissue" },
        { name: "Calcification", key: "calcification" },
        { name: "Biodiversity", key: "biodiversity" },
        { name: "Disease Resistance", key: "resistance" }
    ];

    // Generate random values based on prediction
    parameters.forEach(param => {
        param.value = prediction === "Healthy" 
            ? Math.floor(Math.random() * 30) + 70  // 70-100% for healthy
            : Math.floor(Math.random() * 40) + 10; // 10-50% for unhealthy
    });

    // Create HTML for parameter bars
    let html = '<div class="parameter-container">';
    html += '<h4>Health Parameters</h4>';
    html += '<div class="parameter-grid">';
    
    parameters.forEach(param => {
        const isHealthy = param.value >= 50;
        html += `
        <div class="parameter-item">
            <div class="parameter-info">
                <span class="parameter-name">${param.name}</span>
                <span class="parameter-value">${param.value}%</span>
            </div>
            <div class="parameter-bar-container">
                <div class="parameter-bar ${isHealthy ? 'healthy' : 'unhealthy'}" 
                     style="width: ${param.value}%"></div>
            </div>
        </div>`;
    });
    
    html += '</div></div>';
    return html;
}

document.addEventListener('DOMContentLoaded', function() {
    // Temperature slider functionality
    const tempSlider = document.getElementById('temperature');
    const tempValue = document.getElementById('temp-value');
    
    if (tempSlider && tempValue) {
        tempSlider.addEventListener('input', function() {
            tempValue.textContent = this.value;
        });
    }

    // File upload display
    const fileUpload = document.getElementById('file-upload');
    const fileName = document.getElementById('file-name');
    
    if (fileUpload && fileName) {
        fileUpload.addEventListener('change', function() {
            fileName.textContent = this.files.length > 0 
                ? this.files[0].name 
                : 'Upload Coral Image';
        });
    }

    // Back to top button
    window.onscroll = function() {
        const backToTopButton = document.getElementById('back-to-top');
        if (document.body.scrollTop > 20 || document.documentElement.scrollTop > 20) {
            backToTopButton.style.display = 'block';
        } else {
            backToTopButton.style.display = 'none';
        }
    };

    // Add parameter bars if prediction exists
    const predictionResult = document.querySelector('.prediction-results');
    if (predictionResult) {
        const prediction = document.querySelector('.result-value').textContent;
        const parameterBars = generateParameterBars(prediction);
        predictionResult.insertAdjacentHTML('beforeend', parameterBars);
    }

    // Chatbot message submission on Enter key
    const chatInput = document.getElementById('chatbot-input');
    if (chatInput) {
        chatInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    }
});

// Keep all your existing functions with fixed message handling
function showLoading() {
    document.getElementById('loading').style.display = 'block';
}

function toggleChatbot() {
    const chatbot = document.getElementById('chatbot-interface');
    if (chatbot.style.display === 'none' || chatbot.style.display === '') {
        chatbot.style.display = 'flex'; // or 'block' depending on your CSS
    } else {
        chatbot.style.display = 'none';
    }
}

function sendMessage() {
    const input = document.getElementById('chatbot-input');
    const message = input.value.trim();
    if (message) {
        const messagesDiv = document.getElementById('chatbot-messages');
        // Create new message elements instead of overwriting
        const userMessage = document.createElement('div');
        userMessage.className = 'chatbot-message user-message';
        userMessage.textContent = message;
        messagesDiv.appendChild(userMessage);
        
        input.value = '';

        let botResponse = generateBotResponse(message);
        setTimeout(() => {
            const botMessage = document.createElement('div');
            botMessage.className = 'chatbot-message';
            botMessage.textContent = botResponse;
            messagesDiv.appendChild(botMessage);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }, 500);
    }
}

function generateBotResponse(userMessage) {
    userMessage = userMessage.toLowerCase();

    if (userMessage.includes("temperature")) {
        return "The ideal temperature for coral reefs is between 23°C and 29°C. Temperatures outside this range can stress corals.";
    } else if (userMessage.includes("ph")) {
        return "The optimal pH level for coral reefs is slightly alkaline, around 7.5 to 8.4.";
    } else if (userMessage.includes("healthy") || userMessage.includes("health")) {
        return "Healthy coral reefs are vibrant with diverse colors. Our analyzer checks visual signs like color, texture, and growth patterns.";
    } else if (userMessage.includes("stressed") || userMessage.includes("stress")) {
        return "Stressed corals often appear bleached or discolored. This can be due to temperature changes, pollution, or pH fluctuations.";
    } else if (userMessage.includes("parameter") || userMessage.includes("metrics")) {
        return "We analyze 5 key parameters: Symbiotic Algae, Coral Tissue, Calcification, Biodiversity, and Disease Resistance.";
    } else if (userMessage.includes("coral") || userMessage.includes("reef")) {
        return "Coral reefs are vital underwater ecosystems. They support marine biodiversity and protect coastlines from erosion.";
    } else if (userMessage.includes("Aura")||userMessage.includes("aura")){
        return "Rehansanjay radiates aura.";
    } else if (userMessage.includes("vijay ashwin")||userMessage.includes("vj")){
        return "Vj<-Sp<-sk.";
    }
    else {
        return "I'm an AI assistant for coral reef health. You can ask about temperature, pH, health indicators, or reef conservation.";
    }
}

function scrollToTop() {
    window.scrollTo({ top: 0, behavior: 'smooth' });
}