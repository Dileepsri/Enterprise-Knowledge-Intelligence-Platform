# Contributing to AI Knowledge Operations Platform

Thank you for your interest in contributing!

We welcome improvements, bug fixes, documentation updates, and new features.

---

# Development Setup

## 1. Fork the Repository

Fork this repository to your own GitHub account.

---

## 2. Clone Your Fork

```bash
git clone https://github.com/<your-username>/AI-Knowledge-Operations-Platform.git
```

---

## 3. Create a Virtual Environment

### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Configure Environment Variables

Copy:

```text
.env.example
```

to

```text
.env
```

and provide your own API keys.

---

# Coding Guidelines

Please follow these guidelines:

- Use Python 3.12+
- Follow PEP 8
- Use descriptive variable names
- Add docstrings for public classes and methods
- Prefer type hints
- Keep business logic inside the `services` layer
- Keep API routes lightweight
- Use centralized logging

---

# Pull Request Process

1. Create a feature branch.
2. Commit your changes with clear commit messages.
3. Push your branch.
4. Open a Pull Request describing your changes.

---

# Reporting Issues

When reporting bugs, please include:

- Operating System
- Python Version
- Error Logs
- Steps to Reproduce
- Expected Behavior
- Actual Behavior

---

# Code of Conduct

Please be respectful and constructive when contributing.

We appreciate all contributions that improve the project.