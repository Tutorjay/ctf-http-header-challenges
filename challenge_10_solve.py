import requests

# 1. Configuration
url = "http://147.93.72.212:5001/classwork10"

# Define the headers in the EXACT required order:
headers = {
    # 1st
    "Content-Type": "application/json", 
    # 2nd
    "X-First": "alpha",
    # 3rd
    "X-Second": "beta",
    # 4th
    "X-Third": "gamma"
}

# The request body is an empty JSON object, matching the curl -d '{}'


# 2. Send the POST Request
print(f"Sending POST request to: {url} with precise header ordering...")

response = requests.post(url, headers=headers, )

# 3. Output Results (Simple structure)
print(f"Status Code: {response.status_code}")


print(response.json())