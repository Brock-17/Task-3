# Secure Coding Review Report

**Application:** Vulnerable Login App (`vulnerable_app.py`)
**Language:** Python
**Date:** 2026-01-31

## 1. Executive Summary
A security audit was performed on the `vulnerable_app.py` script. The review identified critical vulnerabilities, specifically SQL Injection potential and poor input handling. Immediate remediation is recommended to prevent data breaches.

## 2. Findings

### Finding 1: SQL Injection (Critical)
**Location:** `login` function, line 6.
**Description:** The application constructs a SQL query by directly concatenating user input (`username` and `password`) into the query string.
**Impact:** An attacker can manipulate the query to bypass authentication or access/modify sensitive database information.
**PoC:** Entering `admin' --` as the username could comment out the password check.
**Remediation:** Use parameterized queries (prepared statements).
*Insecure Code:*
```python
query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
cursor.execute(query)
```
*Secure Code:*
```python
query = "SELECT * FROM users WHERE username = ? AND password = ?"
cursor.execute(query, (username, password))
```

### Finding 2: Lack of Input Validation (Medium)
**Location:** Global
**Description:** There are no length checks or character whitelist checks on the username or password inputs.
**Remediation:** Implement input validation to ensure inputs meet expected formats (e.g., alphanumeric, max length).

### Finding 3: Insecure Password Storage (Theoretical)
**Description:** While not explicitly seen in the mock DB, passwords should never be stored in plain text.
**Remediation:** Use hashing algorithms (like `bcrypt` or `Argon2`) to store password hashes, not plain text.

## 3. Conclusion
The application is currently unsafe for deployment. Implementing parameterized queries is the highest priority fix. 
