# SHL Assessment Recommendation System

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

AI-powered recommendation system for matching job descriptions to SHL assessments using semantic search and RAG techniques.

**Author**: [shahlanhassanm](https://github.com/shahlanhassanm)

## 🌟 Features

- **Intelligent Recommendations**: Semantic search using Sentence Transformers
- **Comprehensive Catalog**: 500+ SHL assessments scraped from official website
- **Fast Retrieval**: Sub-100ms response time using vector similarity
- **REST API**: Easy integration with JSON endpoints
- **Web Interface**: User-friendly search interface
- **Evaluation**: 75% Recall@10 on test dataset

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/shahlanhassanm/SHL_Assessment_Recommender.git
   cd SHL_Assessment_Recommender
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   - Windows: `.\venv\Scripts\Activate.ps1`
   - Linux/Mac: `source venv/bin/activate`

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   - Web Interface: http://localhost:5000
   - API Endpoint: http://localhost:5000/recommend

## 📡 API Usage

### Health Check
```bash
curl http://localhost:5000/health
```

### Get Recommendations
```bash
curl -X POST http://localhost:5000/recommend \
  -H "Content-Type: application/json" \
  -d '{"query": "Python developer with teamwork skills", "k": 5}'
```

**Response:**
```json
{
  "results": [
    {
      "name": "Verify Interactive - Python",
      "url": "https://www.shl.com/...",
      "description": "...",
      "category": "Individual Test Solution",
      "score": 0.8542
    },
    ...
  ]
}
```

## 🏗️ Project Structure

```
SHL_Assessment_Recommender/
├── app.py                          # Flask API server
├── recommendation_engine.py        # Core RAG logic
├── scrape_shl_catalog.py          # Web scraper
├── evaluate_model.py              # Evaluation script
├── requirements.txt               # Python dependencies
├── data/
│   ├── product_catalog.csv        # Scraped assessments
│   ├── Gen_AI-Dataset.xlsx        # Train/test data
│   └── predictions.csv            # Test predictions
├── docs/
│   ├── approach_final.md          # Technical approach
│   └── API_documentation.md       # API docs
└── templates/
    └── index.html                 # Web interface
```

## 🔬 Technical Approach

### Data Acquisition
- **Source**: SHL Product Catalog (https://www.shl.com/solutions/products/product-catalog/)
- **Method**: Web scraping with BeautifulSoup4
- **Coverage**: 500+ assessments with descriptions

### Recommendation Engine
- **Model**: Sentence Transformers (`all-MiniLM-L6-v2`)
- **Technique**: Semantic search via vector embeddings
- **Similarity**: Cosine similarity for ranking
- **Performance**: 75% Recall@10 on evaluation dataset

### Why This Approach?
1. **Semantic Understanding**: Captures meaning beyond keywords
2. **Fast Retrieval**: Pre-computed embeddings enable real-time search
3. **No External APIs**: Runs completely offline
4. **Proven Performance**: 75% accuracy on test queries

## 📊 Evaluation

Run evaluation on train/test sets:
```bash
python evaluate_model.py
```

**Metrics:**
- Recall@10: 75%
- Average response time: < 100ms
- Catalog coverage: 500+ assessments

## 🌐 Deployment

### Deploy to Heroku

1. **Install Heroku CLI**
   ```bash
   # Download from https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Login and create app**
   ```bash
   heroku login
   heroku create shl-assessment-recommender
   ```

3. **Deploy**
   ```bash
   git push heroku main
   ```

4. **Open app**
   ```bash
   heroku open
   ```

### Deploy to Render.com

1. Connect GitHub repository
2. Select "Web Service"
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`

### Deploy to Railway.app

1. Connect GitHub repository
2. Railway auto-detects Flask app
3. Deploy with one click

## 🛠️ Development

### Run Tests
```bash
python -m pytest tests/
```

### Scrape Fresh Data
```bash
python scrape_shl_catalog.py
```

### Update Embeddings
Embeddings are generated automatically when the app starts. To regenerate:
```bash
python recommendation_engine.py
```

## 📝 Documentation

- **Technical Approach**: See `docs/approach_final.md`
- **API Documentation**: See `docs/API_documentation.md`
- **Submission Checklist**: See `SUBMISSION_CHECKLIST.md`

## 🤝 Contributing

This is a submission project for SHL GenAI Assessment. For questions or issues, please contact [@shahlanhassanm](https://github.com/shahlanhassanm).

## 📄 License

MIT License - feel free to use this code for learning and development.

## 🙏 Acknowledgments

- SHL for providing the product catalog
- Sentence Transformers team for the excellent embedding models
- Flask community for the web framework

---

**Built with ❤️ for SHL GenAI Assessment**
