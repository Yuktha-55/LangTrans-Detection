const analyzeBtn = document.getElementById('analyzeBtn');
const inputText = document.getElementById('inputText');
const resultDiv = document.getElementById('result');
const errorDiv = document.getElementById('error');

analyzeBtn.addEventListener('click', async () => {
    const text = inputText.value.trim();
    
    // Reset
    resultDiv.classList.add('hidden');
    errorDiv.classList.add('hidden');
    
    if (!text) {
        showError('Please enter some text.');
        return;
    }

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = 'Analyzing...';

    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text }),
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || 'Something went wrong');
        }

        if (data.error) {
            showError(data.error);
            return;
        }

        // Fill results
        document.getElementById('language').textContent = data.language;
        document.getElementById('sentiment').textContent = data.sentiment;
        document.getElementById('confidence').textContent = data.confidence + '%';

        // Badge
        const badge = document.getElementById('sentimentBadge');
        badge.textContent = `${data.sentiment.toUpperCase()} (${data.confidence}%)`;
        badge.className = 'badge ' + data.sentiment.toLowerCase();

        resultDiv.classList.remove('hidden');
    } catch (err) {
        showError(err.message || 'Failed to analyze text');
    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = 'Analyze';
    }
});

function showError(msg) {
    errorDiv.textContent = msg;
    errorDiv.classList.remove('hidden');
}

// Allow Ctrl+Enter to submit
inputText.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        analyzeBtn.click();
    }
});