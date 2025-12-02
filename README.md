# Selenium Automation Assignment – Websites.co.in  
### Author: Sheetal Jaiswal  
### Tech: Python + Selenium + Pytest

---

## 📌 Overview
This assignment automates 3 flows on **https://www.websites.co.in**:

1. **Homepage validation**
2. **Positive Signup Flow**
3. **Negative Signup (Invalid Email)**

The tests follow good practices:
- Clean locators (grouped in locators.py)
- Explicit waits
- No long XPaths
- No sleeps > 1 sec
- Separate tests for positive & negative cases
- Screenshot of homepage

---

## 📁 Folder Structure

```
selenium_websites_assignment/
│── conftest.py
│── locators.py
│── test_home_and_signup.py
│── test_negative_signup.py
│── README.md
│── homepage.png      ← screenshot saved here

```

---

## 🛠️ Installation & Setup

### 1. Create Virtual Environment
```
python -m venv venv
```

### 2. Activate venv (Windows)
```
venv\Scripts\activate
```

### 3. Install Dependencies
```
pip install -r requirements.txt
```

(If no requirements.txt, install manually:)
```
pip install selenium webdriver-manager pytest
```

---

## ▶️ Running the Tests

Run all tests:
```
pytest -v
```

Run specific file:
```
pytest test_home_and_signup.py -v
pytest test_negative_signup.py -v
```

---

## 📌 Test Details

### ✅ **Test 1: Homepage**

Checks:
- Title contains “Websites”
- Collects top menu items
- Screenshot saved as `homepage.png`

---

### ✅ **Test 2: Positive Signup Flow**

Steps:
- Click **Get Started For Free**
- Detect new tab
- Fill:
  - Full Name  
  - Email  
  - Country Code (auto-selected)  
  - Phone  
  - Password  
- Accept terms  
- Submit form  
- Assert redirect or confirmation

---

### ❌ **Test 3: Negative Signup Flow**

- Open Sign Up page  
- Enter invalid email `abc@`  
- Assert error message: **“Please enter a valid email address.”**  
- Print the error  

---

## 📷 Screenshots

Homepage screenshot auto-saved as:

```
homepage.png
```

---

## ✔ Requirements Covered

| Requirement | Status |
|------------|--------|
| Homepage check | ✔ |
| Signup automation | ✔ |
| Negative case | ✔ |
| Explicit waits | ✔ |
| No long XPaths | ✔ |
| Clean structure | ✔ |
| Two tests minimum | ✔ |
| Screenshot | ✔ |

---

## 🚀 Final Result  
All tests passing:

```
3 passed in 56.66 seconds
```

This assignment is complete and ready for review.
