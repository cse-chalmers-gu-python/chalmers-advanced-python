"""
Functions for parsing URL strings
"""

def get_domain(url):
  """Get domain name from URL, using string processing"""
  pos = url.index("://")
  url = url[pos + 3:]
  pos = url.index("/")
  url = url[:pos]
  return url

def get_query_params(url):
  """Get query string arguments as dict from URL, using string processing"""
  pos = url.index("?")
  qs = url[pos + 1:]
  args = qs.split('&')
  kvs = {}
  for a in args:
    k,v = a.split('=')
    kvs[k] = v
  return kvs

url = "http://www.example.com/films/search?title=Matrix&year=1999"

assert get_domain(url) == "www.example.com"
assert get_query_params(url) == {"title": "Matrix", "year": "1999"}

# ---

from urllib.parse import urlparse, parse_qs

def get_domain_2(url):
  """Get domain name from URL, using urllib.parse library"""
  purl = urlparse(url)
  return purl.netloc

def get_query_params_2(url):
  """Get query string arguments as dict from URL, using urllib.parse library"""
  purl = urlparse(url)
  return parse_qs(purl.query)

assert get_domain_2(url) == "www.example.com"
assert get_query_params_2(url) == {"title": ["Matrix"], "year": ["1999"]}

# ---

url = "http://www.example.com/films/search?title=The%20Matrix&year=1999"
print(get_query_params(url))
print(get_query_params_2(url))
