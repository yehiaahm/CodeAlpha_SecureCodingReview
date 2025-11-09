# Secure Coding Review - CodeAlpha Internship
**Task:** Task 3 - Secure Coding Review  
**Reviewer:** Yehia Ahmed  
**Date:** 2025-11-10

---

## 1. Project Overview
Small Flask web app demonstrating user login and search functionality. Files reviewed:
- vulnerable_app.py
- secure_app.py (proposed fix)

## 2. Summary of Findings
1. **SQL Injection** in `login()` due to string interpolation.  
   - **Impact:** Attacker can bypass authentication or extract/modify database data.
   - **Risk level:** High

2. **Plaintext Password Storage** in DB.  
   - **Impact:** Compromise of password data if DB leaked.
   - **Risk level:** High

3. **Reflected XSS** in `search()` due to rendering unescaped user input.  
   - **Impact:** Session hijacking, CSRF bypass, malicious redirects.
   - **Risk level:** Medium

4. **Debug Mode Enabled** (`debug=True`).  
   - **Impact:** Leakage of stack traces and sensitive info.
   - **Risk level:** Medium

## 3. Recommended Fixes (Implemented)
- Use parameterized queries (prepared statements).
- Hash passwords (e.g., `werkzeug.security.generate_password_hash`).
- Escape/validate user input before rendering (e.g., `markupsafe.escape`).
- Disable debug mode in production.
- Move secrets (secret_key, DB credentials) to environment variables.
- Implement rate limiting, session management, CSRF protection for forms.

## 4. Proof-of-Concept (POC)
- Example exploit for SQL injection (for reviewer use only): `username: ' OR '1'='1` would bypass auth in vulnerable version.
  - **Note:** Do not publish exploit code; only used for validation in controlled environment.

## 5. Remediation Steps Taken
- Attached `secure_app.py` contains the corrected version with fixes implemented.

## 6. Additional Recommendations
- Implement HTTPS (TLS) in deployment.
- Add logging and monitoring for suspicious activity.
- Enforce strong password policies and MFA (2FA).
- Perform dependency scanning regularly.

---

## 7. Files in this repo
- `vulnerable_app.py` - original code (for review only)
- `secure_app.py` - fixed code
- `SECURE_CODING_REVIEW_REPORT.md` - this report
- `README.md` - project summary & run instructions
