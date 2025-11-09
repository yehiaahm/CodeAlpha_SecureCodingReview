# CodeAlpha - Secure Coding Review

This repository contains a simple Flask application used to demonstrate security vulnerabilities and their fixes.

## Files
- `vulnerable_app.py` - original insecure implementation
- `secure_app.py` - fixed implementation with parameterized queries and hashed passwords
- `SECURE_CODING_REVIEW_REPORT.md` - review report with findings and recommendations

## How to run (for demo)
1. Create virtual env:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install flask werkzeug markupsafe
   ```
2. Run:
   ```bash
   python secure_app.py
   ```
3. Open `http://127.0.0.1:5000/`

> Note: This repo is for educational purposes (secure code review). Do not deploy `vulnerable_app.py` in production.
