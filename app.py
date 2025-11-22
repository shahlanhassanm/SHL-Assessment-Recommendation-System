from flask import Flask, request, jsonify
from flask_cors import CORS
from recommendation_engine import RecommendationEngine
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = Flask(__name__)
CORS(app)

# Initialize Recommendation Engine
# This might take a moment to load the model and data
try:
    engine = RecommendationEngine()
    logging.info("Recommendation Engine initialized successfully.")
except Exception as e:
    logging.error(f"Failed to initialize Recommendation Engine: {e}")
    engine = None

@app.route('/health', methods=['GET'])
def health_check():
    status = "healthy" if engine else "degraded"
    return jsonify({"status": status}), 200

@app.route('/recommend', methods=['POST'])
def recommend():
    if not engine:
        return jsonify({"error": "Recommendation Engine not available"}), 503

    data = request.get_json()
    if not data or 'query' not in data:
        return jsonify({"error": "Missing 'query' in request body"}), 400

    query = data['query']
    k = data.get('k', 5)

    try:
        results = engine.search(query, k=int(k))
        return jsonify({"results": results}), 200
    except Exception as e:
        logging.error(f"Error processing recommendation request: {e}")
        return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
