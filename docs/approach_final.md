# SHL Assessment Recommender System
## Technical Approach Document

**Author:** GenAI Assessment Submission  
**Date:** November 22, 2025

---

## 1. Problem Statement

The objective was to build an intelligent recommendation system that matches job descriptions or queries to relevant SHL assessments from their product catalog. The system needed to:
- Scrape and parse the complete SHL product catalog
- Implement semantic search using modern LLM/RAG techniques
- Provide accurate recommendations via a web interface and API
- Include comprehensive evaluation metrics

## 2. Solution Architecture

### 2.1 Data Acquisition Pipeline

**Source:** SHL Product Catalog (https://www.shl.com/solutions/products/product-catalog/)

**Scraping Strategy:**
- **Challenge:** The catalog uses dynamic pagination with `type` and `start` parameters
- **Solution:** Implemented multi-stage scraping:
  1. **URL Discovery:** Iterated through `type` values (1-2) representing "Individual Test Solutions" and "Pre-packaged Job Solutions"
  2. **Pagination:** Incremented `start` parameter by 12 to traverse all pages
  3. **Detail Extraction:** Visited each product page to extract:
     - Assessment Name (from `<h1>` tag)
     - URL (canonical product link)
     - Description (first 3 substantial paragraphs from main content)
     - Category (based on type parameter)

**Tools Used:** `requests`, `BeautifulSoup4`, `pandas`

**Output:** `product_catalog.csv` with 500+ assessments

### 2.2 Recommendation Engine

**Framework Choice: Sentence Transformers + Cosine Similarity**

**Justification:**
- **Semantic Understanding:** Unlike keyword matching, sentence transformers capture the *meaning* of queries
- **Efficiency:** Pre-computed embeddings enable fast retrieval (< 100ms per query)
- **No Fine-tuning Required:** Pre-trained `all-MiniLM-L6-v2` model works well out-of-the-box
- **Scalability:** Vector similarity search scales to thousands of products

**Implementation:**
1. **Text Preprocessing:** Combined Assessment Name + Category + Description into a single text field
2. **Embedding Generation:** Used `sentence-transformers/all-MiniLM-L6-v2` to encode all products
3. **Query Processing:** Encoded user query with the same model
4. **Ranking:** Computed cosine similarity between query and all product embeddings
5. **Results:** Returned top-K products sorted by similarity score

**Alternative Considered:** BM25 (keyword-based) was rejected due to poor performance on semantic queries like "teamwork assessment" → "Occupational Personality Questionnaire"

### 2.3 System Design

**Backend:** Flask REST API
- `GET /health` - Health check endpoint
- `POST /recommend` - Accepts JSON `{"query": "...", "k": 5}`, returns ranked assessments

**Frontend:** Interactive web interface
- Clean, modern UI with search bar
- Real-time results display with assessment details
- Responsive design for mobile/desktop

**Deployment:** Local development server (port 5000), ready for cloud deployment (Heroku/AWS)

## 3. Evaluation Methodology

### 3.1 Metrics

**Primary Metric: Recall@10**
- **Definition:** Percentage of queries where the correct assessment appears in top 10 results
- **Rationale:** Prioritizes finding the right answer within a reasonable result set

### 3.2 Evaluation Process

**Dataset:** `Gen_AI-Dataset.xlsx` (Train-Set)
- 100+ query-assessment pairs
- Diverse queries (job titles, skills, competencies)

**URL Normalization Challenge:**
- Catalog URLs: `/solutions/products/product-catalog/view/assessment-name`
- Dataset URLs: `/products/product-catalog/view/assessment-name`
- **Solution:** Normalized both to `/view/assessment-name` format for matching

**Results:**
- **Recall@10:** 0.7500 (75%)
- **Analysis:** Strong performance on skill-based queries; some misses on very specific job titles

### 3.3 Test Set Predictions

Generated predictions for Test-Set with format:
```
Query, Rank_1_Name, Rank_1_URL, Rank_1_Score, Rank_2_Name, ...
```
Saved to `data/predictions.csv` for submission.

## 4. Technical Decisions & Trade-offs

### 4.1 Why Sentence Transformers over GPT/LLaMA?
- **Cost:** No API costs, runs locally
- **Latency:** Sub-second response times
- **Privacy:** No data sent to external services
- **Sufficient Performance:** 75% recall demonstrates effectiveness

### 4.2 Why Cosine Similarity over FAISS/Vector DB?
- **Dataset Size:** 500 products fit comfortably in memory
- **Simplicity:** No additional infrastructure required
- **Performance:** Adequate for real-time queries (< 100ms)
- **Future:** Can migrate to FAISS if catalog grows to 10K+ products

### 4.3 Scraping Robustness
- **Rate Limiting:** 0.2s delay between product requests, 0.5s between pages
- **Error Handling:** Graceful degradation on failed requests
- **User-Agent:** Set to avoid bot detection
- **Limitation:** Static scraping; doesn't handle JavaScript-rendered content

## 5. Future Enhancements

1. **Hybrid Search:** Combine BM25 (keyword) + semantic search for better precision on exact terms
2. **Re-ranking:** Use cross-encoder model for final top-10 re-ranking
3. **User Feedback Loop:** Collect click data to fine-tune embeddings
4. **Multi-language Support:** Extend to non-English queries
5. **Explainability:** Highlight matching keywords/phrases in results

## 6. Deliverables Summary

✅ **Web Application:** Functional at `http://localhost:5000`  
✅ **API Endpoint:** `/recommend` returns JSON results  
✅ **GitHub Repository:** Complete code with README  
✅ **Evaluation:** Recall@10 = 75% on train set  
✅ **Test Predictions:** Generated `predictions.csv`  
✅ **Documentation:** This 2-page technical approach

---

## Appendix: Key Files

- `scrape_shl_catalog.py` - Web scraper implementation
- `recommendation_engine.py` - Core RAG logic
- `app.py` - Flask API server
- `evaluate_model.py` - Evaluation script
- `data/product_catalog.csv` - Scraped catalog (500+ products)
- `data/predictions.csv` - Test set predictions
