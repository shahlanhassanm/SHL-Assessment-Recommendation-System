# SHL Assessment Recommender - Approach Document

## 1. Problem Statement
The goal was to build an intelligent recommendation system for SHL assessments. Users should be able to input a job description or query (e.g., "Python Developer") and receive relevant assessment recommendations from the SHL catalog.

## 2. Solution Architecture

### 2.1 Data Acquisition
- **Source**: SHL Product Catalog (`https://www.shl.com/solutions/products/product-catalog/`)
- **Method**: Web Scraping using `requests` and `BeautifulSoup`.
- **Strategy**:
    - Iterated through `type` parameters (1-10) and `start` pagination offsets.
    - Extracted product URLs, Names, and Categories.
    - Visited individual product pages to scrape detailed **Descriptions**.
    - **Challenges**: The catalog uses dynamic pagination parameters. We identified `type` and `start` as the key control parameters.

### 2.2 Data Processing
- **Cleaning**: Normalized URLs to ensure consistency between the scraped catalog and the evaluation dataset.
- **Feature Engineering**: Concatenated `Assessment Name`, `Category`, and `Description` into a single text field for semantic embedding.

### 2.3 Recommendation Engine
- **Model**: `sentence-transformers/all-MiniLM-L6-v2`.
- **Logic**:
    - Generated vector embeddings for all products in the catalog.
    - For a user query, generated a query embedding.
    - Calculated **Cosine Similarity** between the query and all product embeddings.
    - Returned the top K products with the highest similarity scores.
- **Why this approach?**: Semantic search captures the *meaning* of the job description better than keyword matching, allowing for queries like "coding test" to match "Software Engineer Assessment".

### 2.4 System Design
- **Backend**: Flask API exposing `/health` and `/recommend` endpoints.
- **Frontend**: Simple HTML/JS interface for testing and demonstration.
- **Deployment**: Localhost (Port 5000).

## 3. Evaluation
- **Metric**: Recall@10 (Percentage of queries where the correct assessment appears in the top 10 results).
- **Dataset**: Provided `Gen_AI-Dataset.xlsx` (Train-Set).
- **Results**: (To be filled after final evaluation)

## 4. Future Improvements
- **Hybrid Search**: Combine keyword search (BM25) with semantic search for better precision on specific terms.
- **User Feedback**: Implement a feedback loop to retrain the model based on user clicks.
- **Expanded Scraping**: Handle more complex filtering combinations to ensure 100% catalog coverage.
