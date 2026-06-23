import pandas as pd
import joblib

model = joblib.load("phishing_model.pkl")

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

sample = pd.DataFrame([[
    1,-1,1,1,1,1,1,0,-1,1,-1,-1,1,1,1,1,1,1,1,0,
    1,1,1,1,-1,-1,1,1,1,1,1
]], columns=columns)

prediction = model.predict(sample)

if prediction[0] == 1:
    print("Prediction: Legitimate Website")
else:
    print("Prediction: Phishing Website")