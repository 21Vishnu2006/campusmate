import httpx

url = "http://127.0.0.1:11434/api/generate"

payload = {
    "model": "llama3.2:1b",
    "prompt": "What is 2+2?",
    "stream": False,
    "options": {
        "num_predict": 20
    }
}

try:
    with httpx.Client(
        trust_env=False,
        timeout=300
    ) as client:

        response = client.post(url, json=payload)
        response.raise_for_status()

        print("HTTP status:", response.status_code)
        print("Answer:", response.json()["response"])

except Exception as e:
    print("Error:", type(e).__name__, str(e))