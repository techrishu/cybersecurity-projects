# 🔐 Cybersecurity Capstone Project

## 📌 Objective

The goal of this project is to build a collection of basic cybersecurity tools using **Python** and **AI techniques**. These tools simulate real-world security utilities and help understand fundamental concepts in cybersecurity.

---

## 🛠️ Tools & Technologies Used

* **Python 3.11**
* **Scikit-learn**
* Standard Python libraries (`socket`, `requests`, etc.)

---

## 🚀 Features / Modules

### 1. 🔑 Login Attempt Monitor

* Simulates a login system
* Tracks login attempts
* Limits retries to prevent brute-force attacks
* Displays success or failure messages

**Example:**

```
Enter username: techrisu  
Enter password: rec@123  
Login Successful ✅
```

---

### 2. 🔒 Password Strength Checker

* Evaluates password strength
* Checks complexity (length, characters, numbers, symbols)
* Provides feedback: Weak / Medium / Strong

**Example:**

```
Enter your password: Rish@123  
Result: Strong Password ✅
```

---

### 3. 🎣 Phishing URL Detector

* Detects whether a URL is potentially malicious or safe
* Uses basic heuristics or ML model (Scikit-learn)

**Example:**

```
Enter URL: https://github.com/techrishu  
Result: Safe Website ✅
```

---

### 4. 🌐 Simple Port Scanner

* Scans a target IP/domain for open ports
* Helps identify exposed services
* Uses socket programming

**Example:**

```
Enter target IP: 64:ff9b::14cf:4952  
Enter port range: 80-443  
Result: Hostname could not be resolved
```

---

### 5. 🛡️ Website Security Checker

* Checks website security features
* Validates HTTPS connection
* Detects important security headers:

  * CSP (Content Security Policy)
  * X-Frame-Options
  * HSTS

**Example:**

```
Checking: https://github.com/techrishu  

Status Code: 200  
HTTPS Enabled ✅  
CSP Header Present ✅  
X-Frame-Options Present ✅  
HSTS Enabled ✅
```

---

## 📂 Project Structure

```
CyberSecurity_Project/
│── login_monitor.py
│── password_checker.py
│── phishing_detector.py
│── port_scanner.py
│── website_security_checker.py
│── README.md
```

---

## ⚙️ How to Run

1. Install Python (3.10+ recommended)
2. Install dependencies:

```
pip install scikit-learn requests
```

3. Run any module:

```
python login_monitor.py
```

---

## 🎯 Learning Outcomes

* Understanding authentication mechanisms
* Basics of network security & port scanning
* Identifying phishing attacks
* Password security best practices
* HTTP security headers and HTTPS importance

---

## 📌 Future Improvements

* Add GUI using Tkinter or PyQt
* Improve phishing detection with advanced ML models
* Add logging and reporting system
* Integrate real-time threat intelligence APIs

---

## 👨‍💻 Author

**Rishabh **

---

## 📜 License

This project is for educational purposes only.

---
