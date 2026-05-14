import requests # default import
from bs4 import BeautifulSoup

link = 'https://www.google.com/search?q=cotacao+dolar'
r = requests.get(link)

print(r)
print(r.text)