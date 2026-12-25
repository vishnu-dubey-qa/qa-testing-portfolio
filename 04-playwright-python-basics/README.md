# Playwright with Python (Beginner Practice)

## Prerequisites
- Python 3.9+ installed on Windows 10

## Setup and Run Instructions
Open Command Prompt or PowerShell inside this folder and run:

```bash
pip install -r requirements.txt
playwright install
python test_login_demo.py
```

## Expected Output
- Chromium opens SauceDemo, logs in with `standard_user`, verifies the Products page, and prints `PASS: Valid login test succeeded.`
- Chromium opens SauceDemo again, attempts an invalid login, verifies the error message, and prints `PASS: Invalid login error validation succeeded.`
