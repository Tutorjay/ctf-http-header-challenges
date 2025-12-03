import requests
url = "http://147.93.72.212:5001/classwork1"
# data = {"event": "request flag"}
content = {"Accept": "application/json", "X-API-Version": "v1"}

response =  requests.get(url, headers=content)
print(response.json())
