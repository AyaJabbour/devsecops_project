# Automated DevSecOps Security Pipeline

## Project Overview

This project implements an automated DevSecOps security pipeline for a Python application using GitHub Actions.

The objective is to integrate automated testing and security analysis into the software development lifecycle to identify vulnerabilities before code integration.

## Technologies

- **Python:** Application development
- **Git & GitHub:** Version control and source code hosting
- **GitHub Actions:** CI/CD automation
- **Pytest:** Automated testing
- **Bandit:** Static Application Security Testing (SAST)
- **Safety:** Python dependency vulnerability scanning
- **Gitleaks:** Secret detection

## Architecture

The pipeline automatically performs the following checks:

1. Source code checkout.
2. Python environment setup.
3. Dependency installation.
4. Automated unit testing.
5. Static security analysis with Bandit.
6. Dependency vulnerability scanning with Safety.
7. Secret detection with Gitleaks.

## Project Structure

```text
DevSecOps-Project/
├── app/
│   └── main.py
├── tests/
│   └── test_main.py
├── .github/
│   └── workflows/
│       └── security.yml
├── requirements.txt
├── README.md
└── .gitignore
```

## Execution

Run the tests:

```bash
python -m pytest -v
```

Run Bandit:

```bash
bandit -r app/ -ll
```

Run Safety:

```bash
safety scan
```

## CI/CD Pipeline

The GitHub Actions workflow is triggered automatically on pushes and pull requests targeting the main branch.

## Expected Outcome

An automated security pipeline that integrates software testing, source code analysis, dependency vulnerability detection and secret scanning.

## Author

Aya Jabbour & Wissal El Haydani