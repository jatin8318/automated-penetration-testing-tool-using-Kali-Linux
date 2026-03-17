# 🛡️ AutoPentest – Automated Vulnerability Scanner & Exploitation Framework

## 📌 Overview

AutoPentest is an advanced cybersecurity project built using Kali Linux that automates the complete penetration testing workflow. It integrates network scanning, vulnerability assessment, and exploitation into a single streamlined tool.

This project demonstrates real-world ethical hacking practices in a controlled lab environment and is designed for educational and research purposes.

---

## 🎯 Features

### 🔍 Reconnaissance

* Automated network scanning using Nmap
* Detects open ports, services, and versions

### 🔐 Vulnerability Scanning

* Web server vulnerability detection using Nikto
* Identifies misconfigurations and outdated services

### 💥 Exploitation (Automated)

* Integration with Metasploit Framework
* Executes predefined exploits in a safe lab environment

### 📊 Reporting

* Generates structured reports combining:

  * Nmap results
  * Nikto findings
  * Metasploit output

### 🌐 Dashboard (Optional)

* Simple web interface using Streamlit
* One-click scanning and result visualization

---

## 🛠️ Technologies Used

* Kali Linux
* Python 3
* Nmap
* Nikto
* Metasploit Framework
* Streamlit

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/AutoPentest.git
cd AutoPentest
```

### 2. Install Dependencies

```bash
sudo apt update
sudo apt install nmap nikto python3-pip
pip install streamlit python-nmap
```

---

## 🚀 Usage

### ▶️ Run Scanner

```bash
python3 scanner.py
```

### 📄 Generate Report

```bash
python3 report.py
```

### 🌐 Run Dashboard

```bash
streamlit run dashboard.py
```

---

## 🧪 Testing Environment

This project is tested in a controlled lab using:

* Kali Linux (attacker machine)
* Metasploitable (target machine)

⚠️ Do NOT use on unauthorized systems.

---

## 📁 Project Structure

```
AutoPentest/
│
├── scanner.py          # Main scanning engine
├── report.py           # Report generator
├── dashboard.py        # Streamlit UI
├── meta.rc             # Metasploit automation script
├── nmap.txt            # Nmap scan results
├── nikto.txt           # Nikto scan results
├── metasploit.txt      # Exploitation results
├── final_report.txt    # Combined report
└── README.md
```

---

## 🔥 How It Works

1. User inputs target IP
2. Nmap scans open ports and services
3. Nikto scans for web vulnerabilities
4. Metasploit attempts controlled exploitation
5. Results are saved and combined into a final report

---

## 📊 Sample Output

* Open ports detected (e.g., FTP, HTTP)
* Vulnerable services identified
* Exploitation success (if applicable in lab)

---

## ⚠️ Disclaimer

This project is created strictly for educational and ethical purposes.
Only use this tool in authorized environments such as:

* Personal lab setups
* Virtual machines (e.g., Metasploitable)

The developer is not responsible for any misuse.

---

## 🎓 Academic Value

This project demonstrates:

* Penetration testing methodology
* Network security analysis
* Vulnerability assessment
* Ethical hacking practices
* Automation using Python

---

## 👨‍💻 Author

Navneet Yadav
Cybersecurity Enthusiast

---

## ⭐ Future Improvements

* AI-based vulnerability prioritization
* PDF report generation
* Multi-target scanning
* Advanced dashboard with charts

---

## 🌟 If you like this project

Give it a ⭐ on GitHub!
