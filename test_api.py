import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def test_health():
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health Check: {response.status_code}")
        print(response.json())
    except Exception as e:
        print(f"Health Check Failed: {e}")

def test_recommend():
    try:
        payload = {"query": "python developer"}
        response = requests.post(f"{BASE_URL}/recommend", json=payload)
        print(f"Recommend Check: {response.status_code}")
        if response.status_code == 200:
            results = response.json().get('results', [])
            print(f"Found {len(results)} recommendations.")
            for res in results:
                print(f"- {res['name']} ({res['score']:.4f})")
        else:
            print(response.text)
    except Exception as e:
        print(f"Recommend Check Failed: {e}")

if __name__ == "__main__":
    test_health()
    test_recommend()
