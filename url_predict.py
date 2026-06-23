import pandas as pd
import joblib
from urllib.parse import urlparse
import re

model = joblib.load("phishing_model.pkl")

url = input("Enter URL: ")

parsed = urlparse(url)

using_ip = 1 if re.match(r"^\d+\.\d+\.\d+\.\d+$", parsed.netloc) else -1
long_url = 1 if len(url) > 75 else -1

shorteners = ["bit.ly", "tinyurl.com", "goo.gl", "t.co"]
short_url = 1 if any(x in url for x in shorteners) else -1

symbol_at = 1 if "@" in url else -1

prefix_suffix = 1 if "-" in parsed.netloc else -1

https = -1 if parsed.scheme == "https" else 1

dots = parsed.netloc.count(".")

if dots <= 1:
    subdomains = -1
elif dots == 2:
    subdomains = 0
else:
    subdomains = 1

features = [
    1,              # Index
    using_ip,
    long_url,
    short_url,
    symbol_at,
    0,              # Redirecting//
    prefix_suffix,
    subdomains,
    https,
    0,0,0,0,0,0,0,0,0,0,0,
    0,0,0,0,0,0,0,0,0,0,0
]

columns = [
    'Index', 'UsingIP', 'LongURL', 'ShortURL', 'Symbol@',
    'Redirecting//', 'PrefixSuffix-', 'SubDomains', 'HTTPS',
    'DomainRegLen', 'Favicon', 'NonStdPort', 'HTTPSDomainURL',
    'RequestURL', 'AnchorURL', 'LinksInScriptTags',
    'ServerFormHandler', 'InfoEmail', 'AbnormalURL',
    'WebsiteForwarding', 'StatusBarCust', 'DisableRightClick',
    'UsingPopupWindow', 'IframeRedirection', 'AgeofDomain',
    'DNSRecording', 'WebsiteTraffic', 'PageRank',
    'GoogleIndex', 'LinksPointingToPage', 'StatsReport'
]

sample = pd.DataFrame([features], columns=columns)

prediction = model.predict(sample)[0]

if prediction == 1:
    print("Legitimate Website")
else:
    print("Phishing Website")