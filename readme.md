# 🛡️ Phishing Threat Detector

## Overview

The Phishing Threat Detector is a Machine Learning based cybersecurity application that predicts whether a website exhibits characteristics of a legitimate website or a phishing website.

The system uses a Logistic Regression model trained on website security indicators and provides real-time predictions through an interactive Streamlit web application.

---

## Features

* Detects potential phishing websites
* Interactive web-based interface using Streamlit
* Machine Learning powered predictions
* User-friendly security indicator selection
* Real-time classification results
* Public deployment support

---

## Technologies Used

* Python
* Pandas
* Scikit-learn
* Streamlit
* Joblib

---

## Dataset Information

The model was trained on a phishing website dataset containing:

* 11,054 records
* 31 website security indicators
* Binary classification target

Examples of security indicators include:

* Uses IP Address
* Uses HTTPS
* Contains @ Symbol
* URL Length
* Subdomains
* Website Traffic
* Google Index Status

---

## Machine Learning Model

Algorithm Used:

* Logistic Regression

Model Performance:

* Accuracy: 93.17%

---

## Project Structure

```text
phishing_detector/
│
├── dataset.csv
├── train_model.py
├── predict.py
├── streamlit_app.py
├── phishing_model.pkl
├── requirements.txt
├── README.md
├── url_test.py
└── url_predict.py
```

---

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the application

```bash
python -m streamlit run streamlit_app.py
```

---

## Usage

1. Open the Streamlit application.
2. Select website security indicators.
3. Click **Analyze Website**.
4. View the prediction result.

Possible outputs:

* Legitimate Website
* Phishing Website

---

## Future Improvements

* Automatic URL analysis
* URL feature extraction
* Risk score generation
* Domain reputation checking
* WHOIS and DNS integration
* Real-time website inspection

---

## Author

Saugata Banerjee

---

## License

This project is developed for educational and academic purposes.
