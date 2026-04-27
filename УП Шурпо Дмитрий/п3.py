from bs4 import BeautifulSoup
import requests

response = requests.get("https://www.securitylab.ru/")
soup = BeautifulSoup(response.text)
artticle = soup.find_all(class_="article-card-title m-0")
s = soup.find("h1")





print(soup)
print(response.status_code)
print(artticle)
print(s)