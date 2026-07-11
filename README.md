# Fraud Detection System

A rule-based fraud detection web application built with **Python** and **Flask**, designed to analyze transaction data and flag potentially suspicious activities in real time.

## 🔍 Overview

This system applies a set of configurable business rules to incoming transactions and automatically flags the ones that look risky, giving users a simple dashboard to monitor and review flagged activity.

## ⚙️ How It Works

Each transaction is checked against 5 detection rules:

1. **High Amount** — flags transactions above a set threshold (₹50,000)
2. **Unusual Location** — flags transactions from locations outside the user's trusted list
3. **Odd-Hour Transaction** — flags transactions made between 12 AM – 5 AM
4. **Round-Number Amount** — flags suspiciously "clean" amounts (e.g. ₹10,000, ₹50,000), a common pattern in test/fraud transactions
5. **Rapid Repeated Transactions** — flags accounts with multiple transactions in a short window

A transaction is marked **Flagged** if it triggers one or more rules, along with the specific reasons — otherwise it's marked **Clean**.

## 🖥️ Features

- Dashboard with live stats (total, flagged, clean, flag rate %)
- Color-coded transaction table (flagged rows highlighted)
- Add new transactions via a form and see them evaluated instantly
- Detail view showing exactly *why* a transaction was flagged

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, Jinja2 templating
- **Data:** In-memory store (easily swappable for MySQL/SQLite)

## 🚀 Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/SANTHU-576/fraud-detection-system.git
cd fraud-detection-system

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## 📁 Project Structure

```
fraud-detection-system/
├── app.py                     # Flask app + fraud detection logic
├── requirements.txt
├── templates/
│   ├── base.html               # Shared layout & styling
│   ├── dashboard.html          # Main dashboard
│   ├── add_transaction.html    # Add transaction form
│   └── detail.html             # Transaction detail / flag reasons
└── README.md
```

## 📌 Future Improvements

- Persist transactions in a real database (MySQL)
- Add user authentication for reviewers
- Replace static thresholds with a machine learning model trained on historical fraud data

---

**Author:** Medidhi V. Naga Sri Surya Satya Santhoshi
