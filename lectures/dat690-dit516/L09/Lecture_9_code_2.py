# How do we create and send requests 
# python -m pip install requests 

import requests 

# How to visit a website from a Python program 

url = "https://chalmers.se"
response = requests.get(url)

print(response)
print(response.status_code)
print(response.cookies)

print(response.content)         # raw byte stream, Image / PDF / audio 

print(response.text)            # html / all text encoded data, for example 'utf-8'

print(response.encoding)