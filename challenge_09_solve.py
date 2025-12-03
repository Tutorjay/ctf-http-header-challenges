import requests

# 1. Configuration
url = "http://147.93.72.212:5001/classwork9"

# The required bypass token header found in the hint
headers = {
    "X-Bypass-Token": "bypass-rate-limit-2025"
}

# 2. Send the GET Request
print(f"Sending GET request to: {url} with Rate Limit Bypass header...")

response = requests.get(url, headers=headers)

# 3. Output Results
# print("\n--- Response Status ---")
print(f"Status Code: {response.status_code}")

# print("\n--- Response Body ---")
# Try to parse as JSON (expected for CTF completion)
print(response.json())
