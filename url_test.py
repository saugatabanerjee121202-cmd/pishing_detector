from urllib.parse import urlparse
import re

url = input("Enter URL: ")

parsed = urlparse(url)

# Using IP
using_ip = 1 if re.match(r"^\d+\.\d+\.\d+\.\d+$", parsed.netloc) else -1

# Long URL
long_url = 1 if len(url) > 75 else -1

# Short URL
shorteners = [
    "bit.ly",
    "tinyurl.com",
    "goo.gl",
    "t.co"
]

short_url = 1 if any(x in url for x in shorteners) else -1

# @ symbol
symbol_at = 1 if "@" in url else -1

# Prefix-Suffix
prefix_suffix = 1 if "-" in parsed.netloc else -1

# HTTPS
https = -1 if parsed.scheme == "https" else 1

# Subdomains
dots = parsed.netloc.count(".")

if dots <= 1:
    subdomains = -1
elif dots == 2:
    subdomains = 0
else:
    subdomains = 1

print("UsingIP:", using_ip)
print("LongURL:", long_url)
print("ShortURL:", short_url)
print("Symbol@:", symbol_at)
print("PrefixSuffix:", prefix_suffix)
print("HTTPS:", https)
print("SubDomains:", subdomains)