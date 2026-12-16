
import requests

url = "https://jsonplaceholder.typicode.com/posts/2"

response = requests.get(url, timeout=15)

print("Status Code:", response.status_code)

data = response.json()

print("\nPOST DETAILS")
print("-" * 40)

print("User ID:", data["userId"])
print("Post ID:", data["id"])
print("Title:", data["title"])

print("\nPost Content:")
print(data["body"])