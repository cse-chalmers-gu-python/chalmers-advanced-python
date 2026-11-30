"""
Parsing an HTML document with high-level BeautifulSoup library
"""

from bs4 import BeautifulSoup
with open("basic.html") as f:
    soup = BeautifulSoup(f, 'html.parser')

for tag in soup.find_all('strong'):
    print(tag.get_text())
