from urllib.parse import parse_qs, urlparse

url = '/api/notes?id=3&title=grocery'

parsed = urlparse(url)

print(parsed.query)

query = parse_qs(parsed.query)
print(query)