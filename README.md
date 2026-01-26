💰 Personal Finance Analyzer (Python)

A command-line Python application to track expenses and analyze spending using rule-based logic with persistent JSON storage.

✨ Features

Add and view expenses

Store data persistently using JSON

Apply category-based spending rules

Get warnings when limits are exceeded

Export monthly reports (CSV)

Modular and scalable code structure

personal-finance-analyzer/
├── main.py
├── storage.py
├── rules_storage.py
├── rule_engine.py
├── report_engine.py
├── exporter.py          
├── expenses.json
├── rules.json
├── README.md


🧠 How It Works

Expenses are saved in expenses.json

Spending rules are defined in rules.json

The rule engine calculates totals and checks limits

Alerts are shown when spending exceeds thresholds

▶️ Run the Project
python main.py

🛠 Tech Used

Python 3

JSON (data storage)

CSV (report export)

🎯 Purpose

This project demonstrates clean Python architecture, data handling, and business-rule implementation in a real-world CLI application.