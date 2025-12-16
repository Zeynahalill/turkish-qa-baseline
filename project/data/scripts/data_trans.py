import requests
from bs4 import BeautifulSoup
url = "https://sorularlaislamiyet.com/soru/10090"
headers = {"User-Agent": "Mozilla/5.0"}
r = requests.get(url, headers=headers)
print("Status code:", r.status_code)
print(r.text[:1000])  # İlk 1000 karakter için 


soup = BeautifulSoup(r.content, "html.parser")


h1 = soup.find("h1", class_="title")


print("Baslik:", h1)

