import requests

import requests

def valdChek(response):

#print(response.json())

    res = requests.get("https://jsonplaceholder.typicode.com/users/1")

    data = response.json()
    
    return data