import requests

print("===================================")
print("        Latest News Headlines      ")
print("===================================\n")

url = "https://newsapi.org/v2/top-headlines?country=us&apiKey=ec0e3010975246f4998da94463fe29ad"

response = requests.get(url)

data = response.json()

articles = data["articles"]

for i, article in enumerate(articles[:5], start=1):
    print(f"{i}. {article['title']}")