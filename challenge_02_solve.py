import requests
url = "http://147.93.72.212:5001/classwork2"
data = {"action": "authenticate"}
content = {"Content-Type": "application/json","X-API-Key": "ctf-api-key-2024"}

response =  requests.post(url, json=data, headers=content)
print(response.json())

import requests
url = "http://147.93.72.212:5001/classwork3?name=daniel"
payload= {"code": "ladiesfirst"}
content = {"Content-Type": "application/json","X-Challenge-Token": "ctf-challenge-2024", "Accept": "application/json", "User-Agent": "curl/8.1.2"}

response =  requests.post(url, headers=content, json=payload)
print(response.json())