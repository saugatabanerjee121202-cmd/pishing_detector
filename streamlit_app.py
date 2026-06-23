import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("phishing_model.pkl")

# Page Title
st.title("🛡️ Phishing Threat Detector")

st.write(
    "Analyze website security indicators and predict whether a website is legitimate or potentially phishing."
)

# Information Box
st.info("""
How to use the indicators:

🟢 Legitimate = Safe or normal website behavior

🟡 Suspicious = Neutral or uncertain behavior

🔴 Phishing = High-risk behavior commonly found in phishing websites

Examples:
• Uses HTTPS → Legitimate
• Contains @ Symbol → Phishing
• Uses IP Address instead of a domain → Phishing
""")

# Feature Columns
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

# Friendly Names
friendly_names = {
    "Index": "Website Index",
    "UsingIP": "Uses IP Address",
    "LongURL": "Long URL Detected",
    "ShortURL": "Uses URL Shortener",
    "Symbol@": "Contains @ Symbol",
    "Redirecting//": "Contains Redirecting //",
    "PrefixSuffix-": "Contains Prefix/Suffix",
    "SubDomains": "Number of Subdomains",
    "HTTPS": "Uses HTTPS",
    "DomainRegLen": "Domain Registration Length",
    "Favicon": "Suspicious Favicon",
    "NonStdPort": "Uses Non-Standard Port",
    "HTTPSDomainURL": "HTTPS in Domain Name",
    "RequestURL": "Suspicious Request URL",
    "AnchorURL": "Suspicious Anchor URL",
    "LinksInScriptTags": "Links in Script Tags",
    "ServerFormHandler": "Server Form Handler",
    "InfoEmail": "Uses Email Collection",
    "AbnormalURL": "Abnormal URL Structure",
    "WebsiteForwarding": "Website Forwarding",
    "StatusBarCust": "Custom Status Bar",
    "DisableRightClick": "Right Click Disabled",
    "UsingPopupWindow": "Uses Popup Windows",
    "IframeRedirection": "Iframe Redirection",
    "AgeofDomain": "Age of Domain",
    "DNSRecording": "DNS Record Available",
    "WebsiteTraffic": "Website Traffic",
    "PageRank": "Page Rank",
    "GoogleIndex": "Indexed by Google",
    "LinksPointingToPage": "Links Pointing To Page",
    "StatsReport": "Statistics Report Available"
}

st.subheader("Website Security Indicators")

mapping = {
    "Legitimate": -1,
    "Suspicious": 0,
    "Phishing": 1
}

values = []

for col in columns:

    label = friendly_names.get(col, col)

    if col == "UsingIP":
        st.caption(
            "Using an IP address instead of a domain name can indicate phishing."
        )

    elif col == "Symbol@":
        st.caption(
            "URLs containing @ symbols are often considered suspicious."
        )

    elif col == "HTTPS":
        st.caption(
            "HTTPS is generally a positive security indicator."
        )

    elif col == "PrefixSuffix-":
        st.caption(
            "Domains with multiple hyphens may be associated with phishing."
        )

    elif col == "ShortURL":
        st.caption(
            "URL shortening services can hide the real destination."
        )

    choice = st.selectbox(
        label,
        ["Legitimate", "Suspicious", "Phishing"],
        key=col
    )

    values.append(mapping[choice])

if st.button("🔍 Analyze Website"):

    sample = pd.DataFrame([values], columns=columns)

    prediction = model.predict(sample)[0]

    if prediction == 1:
        st.success("✅ Legitimate Website")
        st.balloons()

    else:
        st.error("⚠️ Phishing Website Detected")

        st.warning(
            "This website shows characteristics commonly associated with phishing attacks. Proceed with caution."
        )

st.markdown("---")

st.caption(
    "Machine Learning Based Phishing Detection System | Logistic Regression | Accuracy: 93.17%"
)