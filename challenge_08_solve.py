import requests
import hashlib
import hmac
import json

# --- 1. Configuration ---
BASE_URL = "http://147.93.72.212:5001/classwork8"
LOGIN_ENDPOINT = f"{BASE_URL}/login"
DELETE_ENDPOINT = BASE_URL
HMAC_SECRET = "ctf-secret-key-2025-do-not-share-in-production"
SESSION_ID = "ctf-session-5u48p43c2piajum0e2ruu71vs1"

# --- 2. Step 1: Login to Get Challenge and Token ---
login_data = {"username": "student", "password": "pass123"}
login_headers = {"Content-Type": "application/json"}

login_response = requests.post(LOGIN_ENDPOINT, headers=login_headers, json=login_data)
# Force an exception for bad status codes (4xx/5xx) without using 'if'
login_response.raise_for_status() 

login_result = login_response.json()
CHALLENGE = login_result.get("challenge")
TOKEN = login_result.get("token")

# --- 3. Step 2 & 3: Compute MD5 Hash and HMAC Signature ---

# CHALLENGE response (MD5 Hash)
md5_hash = hashlib.md5(CHALLENGE.encode('utf-8')).hexdigest()
RESPONSE = md5_hash

# Create the compact JSON string for signing
payload_dict = {"challenge": CHALLENGE, "response": RESPONSE}
PAYLOAD_STRING = json.dumps(payload_dict, separators=(',', ':'))

# HMAC Signature (SHA256)
signature = hmac.new(
    HMAC_SECRET.encode('utf-8'),
    PAYLOAD_STRING.encode('utf-8'),
    hashlib.sha256
).hexdigest()
SIGNATURE = signature

# --- 4. Step 4: Send Signed DELETE Request ---

final_headers = {
    "Content-Type": "application/json",
    "X-Custom-Header": "secretvalue",
    "Authorization": f"Bearer {TOKEN}",
    "X-Payload-Signature": SIGNATURE,
    "Cookie": f"sessionid={SESSION_ID}"
}

# Send the DELETE Request
delete_response = requests.delete(DELETE_ENDPOINT, headers=final_headers, data=PAYLOAD_STRING)
delete_response.raise_for_status() # Force an exception for bad status codes

# 5. Output Results
print(delete_response.status_code)
print(delete_response.text)