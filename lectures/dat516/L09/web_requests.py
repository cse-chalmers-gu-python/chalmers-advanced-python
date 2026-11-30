"""
Making an HTTP request
"""

import requests as r
url = "https://www.cse.chalmers.se/~aarne/"
req = r.get(url)

print(req.status_code)
for k,v in req.headers.items():
    print(f"{k}: {v}")
print(req.text)
