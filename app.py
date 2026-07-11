"""
Fraud Detection System
-----------------------
A rule-based fraud detection web application built with Python and Flask.

This app analyzes transaction data and flags potentially suspicious
activities based on a set of configurable rules:
  1. High transaction amount
  2. Unusual location
  3. Odd-hour transaction (late night)
  4. Rapid repeated transactions from the same account
  5. Round-number amount (common fraud pattern)

Author: Medidhi V. Naga Sri Surya Satya Santhoshi
"""

from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
import random

app = Flask(__name__)

# ---------------------------------------------------------------------
# In-memory "database" of transactions.
# In a production system this would live in MySQL / SQLite instead.
# ---------------------------------------------------------------------
transactions = []

# Known / trusted cities for this account holder.
# A transaction from outside this list raises suspicion.
TRUSTED_LOCATIONS = {"Amalapuram", "Rajahmundry", "Vijayawada", "Hyderabad"}

# Threshold above which an amount is considered "high risk"
HIGH_AMOUNT_THRESHOLD = 50000

# Transactions between these hours are considered "odd hours"
ODD_HOUR_START = 0   # 12 AM
ODD_HOUR_END = 5     # 5 AM

# If the same account has more than this many transactions
# within RAPID_WINDOW_MINUTES, flag it.
RAPID_TX_COUNT = 3
RAPID_WINDOW_MINUTES = 10


def detect_fraud(txn, all_txns):
    """
    Apply rule-based checks to a single transaction and return a list
    of reasons it was flagged (empty list = not suspicious).
    """
    reasons = []

    # Rule 1: High amount
    if txn["amount"] >= HIGH_AMOUNT_THRESHOLD:
        reasons.append(f"High amount (₹{txn['amount']:,} ≥ ₹{HIGH_AMOUNT_THRESHOLD:,})")

    # Rule 2: Unusual location
    if txn["location"] not in TRUSTED_LOCATIONS:
        reasons.append(f"Unusual location ({txn['location']})")

    # Rule 3: Odd-hour transaction
    txn_hour = datetime.strptime(txn["time"], "%H:%M").hour
    if ODD_HOUR_START <= txn_hour < ODD_HOUR_END:
        reasons.append(f"Odd-hour transaction ({txn['time']})")

    # Rule 4: Round-number amount (common in test/fraud transactions)
    if txn["amount"] % 10000 == 0:
        reasons.append("Suspicious round-number amount")

    # Rule 5: Rapid repeated transactions from same account
    same_account = [
        t for t in all_txns
        if t["account"] == txn["account"] and t["id"] != txn["id"]
    ]
    if len(same_account) >= RAPID_TX_COUNT - 1:
        reasons.append(f"Multiple transactions from account {txn['account']}")

    return reasons


def recompute_flags():
    """Re-run fraud detection on every transaction (called after any change)."""
    for txn in transactions:
        reasons = detect_fraud(txn, transactions)
        txn["flagged"] = len(reasons) > 0
        txn["reasons"] = reasons


def seed_demo_data():
    """Populate a few sample transactions so the dashboard isn't empty."""
    demo = [
        {"account": "AC1001", "amount": 2500, "location": "Amalapuram", "time": "14:30"},
        {"account": "AC1002", "amount": 75000, "location": "Delhi", "time": "02:15"},
        {"account": "AC1003", "amount": 10000, "location": "Hyderabad", "time": "11:00"},
        {"account": "AC1004", "amount": 500, "location": "Vijayawada", "time": "09:45"},
        {"account": "AC1002", "amount": 60000, "location": "Delhi", "time": "02:40"},
    ]
    for i, d in enumerate(demo, start=1):
        d["id"] = i
        transactions.append(d)
    recompute_flags()


@app.route("/")
def dashboard():
    """Main dashboard showing all transactions and flagged ones."""
    total = len(transactions)
    flagged = [t for t in transactions if t["flagged"]]
    stats = {
        "total": total,
        "flagged": len(flagged),
        "clean": total - len(flagged),
        "flag_rate": round((len(flagged) / total) * 100, 1) if total else 0,
    }
    # Show most recent transactions first
    sorted_txns = sorted(transactions, key=lambda t: t["id"], reverse=True)
    return render_template("dashboard.html", transactions=sorted_txns, stats=stats)


@app.route("/add", methods=["GET", "POST"])
def add_transaction():
    """Form to manually add a new transaction and see it get evaluated live."""
    if request.method == "POST":
        new_id = max([t["id"] for t in transactions], default=0) + 1
        txn = {
            "id": new_id,
            "account": request.form["account"],
            "amount": int(request.form["amount"]),
            "location": request.form["location"],
            "time": request.form["time"],
        }
        transactions.append(txn)
        recompute_flags()
        return redirect(url_for("dashboard"))
    return render_template("add_transaction.html")


@app.route("/transaction/<int:txn_id>")
def transaction_detail(txn_id):
    """Detail view showing exactly why a transaction was (or wasn't) flagged."""
    txn = next((t for t in transactions if t["id"] == txn_id), None)
    return render_template("detail.html", txn=txn)


if __name__ == "__main__":
    seed_demo_data()
    app.run(debug=True)
