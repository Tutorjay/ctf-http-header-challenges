import requests

# 1. Configuration
url = "http://147.93.72.212:5001/classwork7?access=granted"
payload = {"name": "cyber", "level": 5}

# 2. Define Headers
headers = {
    "Content-Type": "application/json",
    "X-Custom-Header": "QPD3f%opvalue",
    "X-Code-Name": "agent-007",
    "Referer": "https://trusted-client.local/dashboard",
    "User-Agent": "curl/8.1.2",
    "Cookie": "sessionid=ctf-session-5u48p43c2piajum0e2ruu71vs1"
}

# 3. Send the OPTIONS Request
response = requests.options(url, headers=headers, json=payload)

# 4. Print Raw Status, Headers, and Body
print(response.status_code)
print(response.headers)
print(response.text)