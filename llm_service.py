import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def extract_invoice_data(text):

    prompt = f"""
Extract structured data from this invoice:

{text}

Return in JSON:
- vendor
- date
- total_amount
- items
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    return result["choices"][0]["message"]["content"]