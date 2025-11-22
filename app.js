const queryInput = document.getElementById('queryInput');
const searchBtn = document.getElementById('searchBtn');
const resultsDiv = document.getElementById('results');

searchBtn.addEventListener('click', fetchRecommendations);
queryInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') fetchRecommendations();
});

async function fetchRecommendations() {
    const query = queryInput.value.trim();
    if (!query) return;

    resultsDiv.innerHTML = '<p style="text-align:center; color:#666;">Searching...</p>';

    try {
        const response = await fetch('http://127.0.0.1:5000/recommend', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ query: query })
        });

        if (!response.ok) {
            throw new Error('Network response was not ok');
        }

        const data = await response.json();
        displayResults(data.results);

    } catch (error) {
        console.error('Error:', error);
        resultsDiv.innerHTML = '<p style="text-align:center; color:red;">An error occurred. Please ensure the backend is running.</p>';
    }
}

function displayResults(results) {
    resultsDiv.innerHTML = '';

    if (results.length === 0) {
        resultsDiv.innerHTML = '<p style="text-align:center; color:#666;">No recommendations found.</p>';
        return;
    }

    results.forEach(item => {
        const card = document.createElement('div');
        card.className = 'card';
        
        const scorePercent = (item.score * 100).toFixed(1);
        
        card.innerHTML = `
            <span class="category">${item.category}</span>
            <h3>${item.name}</h3>
            <p>${item.description.substring(0, 150)}...</p>
            <a href="${item.url}" target="_blank">View Assessment &rarr;</a>
            <span class="score">Match Score: ${scorePercent}%</span>
        `;
        
        resultsDiv.appendChild(card);
    });
}
