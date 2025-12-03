import requests

# 1. Configuration
url = "http://147.93.72.212:5001/classwork2?name=daniel"
headers = {
    "Content-Type": "application/json",
    "X-API-Key": "ctf-api-key-2024"
}
payload = {
    "action": "authenticate"
}

# 4. Send the POST Request
# The 'json' parameter automatically serializes the dict to JSON and sets Content-Type
response = requests.post(url, headers=headers, json=payload)

# 5. Output Results
print(f"Status Code: {response.status_code}")

print(response.json())