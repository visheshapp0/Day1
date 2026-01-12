# 📘 Python Testing Project – Setup & Execution Guide

This project demonstrates **Python development and testing** using **Pytest**, along with **API interaction** using the `requests` library.
It covers **file handling**, **JSON processing**, **CSV generation**, and **automated testing**.

---

## 🛠️ Prerequisites

Before starting, make sure you have the following installed on your system:

* **Python 3.8 or above**
* **pip** (Python package manager)
* **Git** *(optional, for cloning the repository)*

### Check Python Installation

```bash
python --version
```

---

## 📦 Project Dependencies

The project uses the following Python libraries:

```
certifi==2026.1.4
charset-normalizer==3.4.4
colorama==0.4.6
idna==3.11
iniconfig==2.3.0
packaging==25.0
pluggy==1.6.0
Pygments==2.19.2
pytest==9.0.2
requests==2.32.5
urllib3==2.6.3
```

📌 All dependencies are listed in the **`requirements.txt`** file.

---

## ⚙️ Step-by-Step Installation

### 🔹 Step 1: Clone the Repository *(Optional)*

```bash
git clone <repository-url>
cd PythonTest
```

**OR**

Download the project manually and navigate to the project folder.

---

### 🔹 Step 2: Create a Virtual Environment *(Recommended)*

```bash
python -m venv venv
```

#### Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Mac / Linux**

```bash
source venv/bin/activate
```

---

### 🔹 Step 3: Install Required Dependencies

```bash
pip install -r requirements.txt
```

This installs all required modules for running the application and test cases.

---

## ▶️ How to Run the Application

If your project includes a Python script (e.g., `filePro.py`):

```bash
python filePro.py
```

### This will:

* Read data from a **JSON file**
* Process the data
* Write the output to a **CSV file**

---

## 🧪 How to Run Pytest Test Cases

Ensure you are in the **project root directory**.

```bash
pytest -v
```

### Expected Output

```
==================== test session starts ====================
collected X items

test/test_filePro.py::test_randomData PASSED
===================== X passed in 0.XXs =====================
```

---

## 📂 Project Structure (Example)

```
PythonTest/
│
├── filePro.py
├── requirements.txt
├── data.json
├── output.csv
│
└── test/
    └── test_filePro.py
```

---

## ✅ Features Covered

* File I/O operations (**JSON & CSV**)
* Automated testing using **Pytest**
* API testing using **requests**
* Exception handling
* Version control using **GitHub**

---

## 🧠 Notes

* Ensure the **virtual environment** is activated before running the project
* Always run **pytest from the project root directory**
* Update `requirements.txt` if new dependencies are added

---

## 👤 Author

**Vishesh Mishra**
