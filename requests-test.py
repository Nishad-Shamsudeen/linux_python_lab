import requests

url = "https://jsonplaceholder.typicode.com/todos/1/wrong"

try:
    response = requests.get(url, timeout=5)
    
    if response.status_code ==200:
        print("Request Successful")
    else:
        print("Request failed")

    response.raise_for_status() # If the API Fails it will raise the error
    # print(response.text)
    
    data=response.json()

    # print(data)
except Exception as e:
    print ("HTTP Error:",e)