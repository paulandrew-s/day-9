import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

response = requests.get("{}/users/1".format(BASE_URL), verify=False)
print(response.status_code)
print(response.json())

new_post = {"title": "Hello", "body":"World", "userId":50}
response = requests.post("{}/posts".format(BASE_URL), json=new_post)
print(response.status_code())
print(response.json())

response = requests.patch(f'{BASE_URL}/posts/1', json={'title':'updated'}, verify=False)
print(response.status_code)
print(response.json())

response = requests.delete(f"{BASE_URL}/posts/1", verify=False)
print(response.status_code)
print(response.json())