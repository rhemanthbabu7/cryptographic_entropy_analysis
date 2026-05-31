# Cryptographic Entropy Analysis for Secure Password Generation
A Python-based cybersecurity project for **secure password generation and cryptographic entropy analysis** using a **Cryptographically Secure Pseudo-Random Number Generator (CSPRNG)**.

This project generates strong passwords, evaluates password entropy, validates password policies, classifies password strength, and estimates brute-force cracking time.

---
## Project Overview

Passwords are the first layer of defense in cybersecurity. Weak or predictable passwords are vulnerable to:

- Dictionary attacks
- Brute-force attacks
- Credential stuffing
- Pattern-based password cracking

This project solves that problem by:

- Generating cryptographically secure passwords
- Measuring password entropy
- Evaluating password strength
- Validating password complexity
- Estimating brute-force cracking resistance

The system uses Python's `secrets` module, which relies on secure operating system entropy sources to implement **CSPRNG-based password generation**.

---

## Features

- Secure password generation using CSPRNG (`secrets`)
- Cryptographic entropy analysis
- Password strength classification
- Password validation system
- Brute-force attack time estimation
- Configurable password length using `.env`
- Modular project architecture
- Logging support
- Unit testing with `pytest`

---

## Technologies Used

- Python 3.12
- Python Secrets Module (CSPRNG)
- Pytest
- Python Dotenv
- Logging Module
- Math Module

---

## Cryptographic Concepts Used

### 1. CSPRNG (Cryptographically Secure Pseudo-Random Number Generator)

The project uses Python’s `secrets` module for secure password generation.

### 2. Entropy Analysis

Password entropy measures unpredictability.
Formula:
            H = L × log₂(N)
            
Where:

- H = entropy (bits)
- L = password length
- N = character set size

Higher entropy means stronger passwords.

### 3. Brute Force Estimation

The project estimates how long a password would take to crack using brute-force attacks.

Formula: Time = 2^Entropy / guesses_per_second
---

## Installation

### 1. Clone Repository
git clone 

### 2. Navigate to Project
cd cryptogrphic_entropy_analysis

### 3. Create Virtual Environment
Terminal:- pythom -m venv venv
Activate:- venv\Scripts\activate

### 4. Install Dependencies
Terminal :- pip install -r requirements.txt

### 5. Configuration
Edit `.env` file, you can modify password length.
example:- In .env file PASSWORD_LENGTH=24

### 6. Execute
Terminal :- python run.py

---
## Output
--------------------------------------------------
Cryptographic Entropy Analyzer
--------------------------------------------------

Generated Password: hD@92!ksLz#Qx7&
Entropy: 104.87 bits
Strength: Very Strong
Estimated crack time: 130000000000 years

Validation
length: True
uppercase: True
lowercase: True
digits: True
special_characters: True

---
## Running Tests

### 1.Execute
Terminal:- pytest

Expected:

=====================
3 passed
=====================`
---

## Learning Outcomes

By building this project, I Learned :-

- Cryptographic entropy analysis
- Secure password generation
- CSPRNG implementation
- Password strength evaluation
- Modular Python architecture
- Environment variables
- Unit testing with pytest
- Cybersecurity fundamentals

---

## Author

**REPALLE HEMANTH BABU**
Cybersecurity | AI | Python Developer

GitHub: https://github.com/rhemanthbabu7