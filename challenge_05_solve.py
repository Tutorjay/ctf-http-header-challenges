import requests
import json

# --- 1. Configuration ---
url = "http://147.93.72.212:5001/classwork5"

# !!! IMPORTANT !!!
# Replace this with a VALID, unexpired JWT before running!
# The provided token will likely be expired.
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

def send_request(method_name, http_method_func):
    """Sends the request using the specified HTTP method and prints the result."""
    print("=" * 40)
    print(f"🚀 Attempting {method_name} request...")
    
    try:
        # Execute the request using the passed function (requests.delete, requests.patch, etc.)
        response = http_method_func(url, headers=headers, json=data)
        
        # Output Results
        print(f"Status Code: {response.status_code}")
        
        # Attempt to print JSON response
        try:
            print("Response Body (JSON):", response.json())
        except requests.exceptions.JSONDecodeError:
            # If not JSON, print the raw text (e.g., HTML error or simple string)
            print("Response Body (Text):", response.text)

    except requests.exceptions.RequestException as e:
        print(f"❌ Connection Error for {method_name}: {e}")
        
    print("=" * 40)
    print("\n")

# --- 4. Execute Tests ---

# Test DELETE
send_request("DELETE", requests.delete)

# Test PATCH
send_request("PATCH", requests.patch)

# Test PUT
send_request("PUT", requests.put)