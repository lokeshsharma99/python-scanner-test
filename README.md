# Python Dependency Scanner Test Repository

This repository contains intentionally deprecated and vulnerable dependencies for testing dependency scanners.

## Dependencies

This project includes the following dependencies with known issues:

1. **Flask** (0.12.2) - ⚠️ OLD VERSION - Web framework with known vulnerabilities
2. **requests** (2.6.0) - ⚠️ OLD VERSION - HTTP library with security issues
3. **Jinja2** (2.10) - ⚠️ OLD VERSION - Template engine with vulnerabilities
4. **pycrypto** (2.6.1) - ⚠️ DEPRECATED - Cryptography library (replaced by 'pycryptodome')
5. **PyYAML** (3.12) - ⚠️ OLD VERSION - YAML parser with known vulnerabilities

## Installation

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Running

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Scanning for Vulnerabilities

You can scan this repository using various tools:

```bash
# Using pip-audit
pip install pip-audit
pip-audit

# Using Safety
pip install safety
safety check

# Using Snyk
snyk test --file=requirements.txt

# Using Bandit (for code security issues)
pip install bandit
bandit -r .
```

## Expected Vulnerabilities

Scanners should detect:
- Multiple CVEs in Flask 0.12.2
- Security vulnerabilities in old requests version
- Jinja2 template injection vulnerabilities
- PyCrypto being deprecated and unmaintained
- PyYAML arbitrary code execution vulnerabilities
