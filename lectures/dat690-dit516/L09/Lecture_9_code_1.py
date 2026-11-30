# parse a url to find its parts 

from urllib.parse import urlparse, urlencode 

url_string = "https://cse-chalmers-gu-python.github.io/chalmers-advanced-python/lecture-notes?program=TKITE&year=2026#9-web-programming"

url_parsed = urlparse(url_string)

# print(url_parsed)

# for field, value in url_parsed._asdict().items():
#     print(f'{field:<15}: {value}')

base_url = "https://chalmers.se/search"

query_params = {
    "q": "Python web development for nätverk",
    "language": "en",
    "page": 1,
    "limit": 20,
    "sort": "relevance",
    "include_archived": False
}

url = base_url + urlencode(query_params)
print(url)