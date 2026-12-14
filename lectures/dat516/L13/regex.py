# Load example text from file
with open("text.txt") as f:
    text = f.read()

import re

# A collection of regular expressions, with descriptions
regexes: list[tuple[str,str]] = [
    (r"cat", "the characters 'cat'"),
    (r"cat|dog", "either the characters 'cat' or 'dog'"),
    (r"\s(cat|dog)\s", "either the words 'cat' or 'dog' (surrounded by whitespace)"),
    (r"\d{3}", "three-digit number"),
    (r"[A-Z][a-z]+", "word beginning with uppercase and continuing lowercase (min length 2)"),
    (r"\d\d\d\s?\d\d", "Swedish postal code, with optional space in betwen"),
    (r"\d{4}-\d{2}-\d{2}", "date in YYYY-MM-DD format"),
    (r"\"[^\"]+\"", "text inside quotes"),
    (r"[A-Z]+\.[a-z]+", "file name and extension"),
    (r"[^\s]+@[a-z]+\.+[a-z]{2,}", "email address"),
]

# Run each regex against example text and show matches
i = 1
for regex,desc in regexes:
    print(f"{i:0>2}. r\"\033[31m{regex}\033[0m\"")
    print(f"    \033[90m{desc}\033[0m")
    print('   ', re.findall(regex, text))
    print()
    i += 1
