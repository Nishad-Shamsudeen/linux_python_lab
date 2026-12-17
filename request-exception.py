import requests

url="https://jsonplaceholder.typicodeaaa.com"

try:
    response=requests.get(url,timeout=5)

    response.raise_for_status()
except requests.exceptions.RequestException as e: #Can catch network-related exceptions
    print("HTTPS Erro:",e)
print("completed!!!!")
# print(response.json())