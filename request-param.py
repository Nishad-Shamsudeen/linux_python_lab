import requests

url="https://jsonplaceholder.typicode.com/posts?"

try:
    response=requests.get(url,timeout=5,
                          params={"userId":"1"})

    response.raise_for_status()
except Exception as e:
    print("HTTPS Erro:",e)
print(response.json())