# 🔐 HashVALIDATORS: Advanced Forensic File Integrity & Audit Suite

**HashVALIDATORS** is a professional-grade cybersecurity utility designed to ensure **data integrity**, support **forensic investigations**, and detect **unauthorized file modifications**.

It enables security analysts to:
- Generate **cryptographic fingerprints (hashes)**
- Validate file authenticity
- Perform **deep differential analysis** on suspicious changes

---

## 🏗️ System Architecture

The application follows a modular **Security-by-Design** approach, where each component is specialized for a specific task.

---

### ⚙️ 1. Cryptographic Engine (Generation)

- **🔢 Multi-Algorithm Support**
  - MD5 *(Legacy)*
  - SHA-1 *(Compatibility)*
  - SHA-256 *(Industry Standard)*
  - SHA-512 *(High Security)*

- **🧠 Memory-Efficient Processing**
  - Uses **4096-byte chunking**
  - Handles large files without exhausting system RAM

---

### ✅ 2. Integrity Validator (Verification)

- **📏 Format Validation**
  - Regex-based validation ensures correct hash format
  - Example: SHA-256 → exactly **64 hexadecimal characters**

- **⚡ Real-Time Comparison**
  - Instantly checks:
    - ✔ Match  
    - ❌ Mismatch  

---

### 🔍 3. Forensic Delta Engine (Analysis)

- **📊 Sequential Comparison**
  - Uses `ndiff` algorithm for:
    - Line-by-line analysis
    - Character-level detection

- **🎨 Visual Highlighting**
  - 🟢 Additions → Green  
  - 🔴 Deletions → Red  

---

### 📂 4. Enterprise Scalability (Batch Scanning)

- **🔄 Directory Recursion**
  - Uses `os.walk()` to scan:
    - Nested folders
    - Large directory structures

- **📄 Manifest Export**
  - Generates:
    ```
    checksums_manifest.txt
    ```
  - Serves as a **baseline for audits and integrity tracking**

---

## 🧪 Industrial Test Cases & Scenarios

| 🔍 Scenario           | 📄 Target File | ✏️ Modification Type                | ✅ Expected Result |
|----------------------|--------------|------------------------------------|------------------|
| **Config Tampering** | `server.conf` | `ALLOW_AUTH: FALSE → TRUE`         | 🚨 Integrity breach detected |
| **Financial Fraud**  | `ledger.csv`  | `$100 → $900`                      | ❌ Hash mismatch |
| **Code Injection**   | `auth.py`     | Malicious code added               | ⚠️ New lines flagged |

---

## 🚀 Installation & Deployment

### 📋 Prerequisites

- Python **3.10+**
- Flask **3.0+**

---

### 📥 Setup Instructions

#### 1️⃣ Clone Repository
```bash
git clone https://github.com/user/hashguard-pro.git
cd hashguard-pro
````

#### 2️⃣ Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

#### 3️⃣ Install Dependencies

```bash
pip install flask
```

#### 4️⃣ Run Application

```bash
python app.py
```

🌐 Access the dashboard at:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## 📊 Performance & Limitations

### ⚡ Performance

* Optimized for **text-based files**:

  * `.txt`, `.py`, `.json`, `.csv`

### ⚠️ Limitations

* Large file diffs may:

  * Slow down due to **browser rendering limits**
  * Affect UI responsiveness for multi-GB files

---

## 🧠 Key Highlights

* ✔ Fast hash generation
* ✔ Accurate integrity verification
* ✔ Deep forensic comparison
* ✔ Scalable directory scanning
* ✔ Audit-ready reporting

---

## 📚 References

1. File Integrity Checker – https://github.com/ramyardaneshgar/File-Integrity-Checker
2. Python Documentation – `hashlib`
3. Python Documentation – `difflib`
4. Flask-Hashing Documentation - https://flask-hashing.readthedocs.io/
5. Building a Digital Forensics File Hasher Tool in Python - https://medium.com/@trueprogresstech/building-a-digital-forensics-file-hasher-tool-in-python-for-data-integrity-and-security-1d5e79a9ad19

---

## 🎯 Future Enhancements

* 🔐 Integration with cloud storage (AWS S3, Google Drive)
* 📊 Advanced visualization dashboard
* 🤖 AI-based anomaly detection
* 📁 Support for binary diff analysis

---
