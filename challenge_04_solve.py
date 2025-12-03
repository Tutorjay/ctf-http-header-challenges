import requests

# 1. Configuration
url = "http://147.93.72.212:5001/classwork4"

# 2. Define Headers
# These headers are sent as part of the CORS preflight request
headers = {
    "Origin": "http://localhost:3000",
    "Access-Control-Request-Method": "POST",
    "Access-Control-Request-Headers": "X-Challenge-Token",
    "X-Options-Token": "cors-preflight-2024",
    "Content-Type": "application/json",
    "User-Agent": "curl/8.1.2",
}

# 3. Send the OPTIONS Request
# The requests.options() function is used for the OPTIONS method
response = requests.options(url, headers=headers)

# 4. Output Results
# We print the status code, headers, and body text
print(response.status_code)
print(response.headers)
print(response.text)