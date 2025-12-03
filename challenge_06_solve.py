import requests
import json

# --- 1. Configuration ---
url = "http://147.93.72.212:5001/classwork5"

# !!! IMPORTANT !!!
# Replace this with a VALID, unexpired JWT before running!
VALID_JWT_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0IiwibmFtZSI6ImFkbWluIiwiYWRtaW4iOnRydWUsImlhdCI6MTc2NDc5NDkwMywiZXhwIjoxNzY0Nzk4NTAzfQ.Y3bwxad6tjUvK2yIp-2Un1fjapyq7RNFuizJq4F5FBg"

# 2. Define Headers
headers = {
    "Authorization": f"Bearer {VALID_JWT_TOKEN}",
    "Content-Type": "application/json",
    "X-Custom-Header": "secretvalue",
    "Cookie": "sessionid=ctf-session-5u48p43c2piajum0e2ruu71vs1"
}

# 3. Define Body (Empty JSON body)
data = {} 

print("=" * 40)
print("🚀 Attempting PUT request...")

# --- 4. Send the PUT Request ---
response = requests.put(url, headers=headers, json=data)

# Force an exception if the status code is 4xx or 5xx
response.raise_for_status()

# 5. Output Results
print(f"Status Code: {response.status_code}")
print("Response Body (JSON):", response.json())