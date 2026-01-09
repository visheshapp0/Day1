import requests

response = requests.get("https://jsonplaceholder.typicode.com/users/1")
#print(response.json())

data = response.json()
print(data)
print(data['name']," ", data['email'], " ", data['phone'])

print(data['address']['street'], " ", data['address']['city'], " ", data['address']['zipcode'])

assert response.status_code == 200

print(response.status_code)