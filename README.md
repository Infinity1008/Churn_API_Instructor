# 🧑‍🏫 Instructor’s Guide for Auto-Grading Customer Churn Capstone Project

This document explains how to clone, set up, and run the automated tests you’ll use to grade student submissions for the **Customer Churn API** capstone.

---

## 📋 Overview

Students build a Flask-based inference API and a batch-scoring script. You will verify correctness by:
1. Testing the `/predict` endpoint with a sample payload.
2. Running a batch job against `all_customers.csv`.

---

## 🛠 Prerequisites

- **Python 3.8+** installed  
- **Git** for cloning student repositories  
- Recommended: use a **virtual environment**

---

## 🔧 Setup & Installation

1. **Clone the student repo**  
   ```bash
   git clone <STUDENT_GIT_URL> student-repo
   cd student-repo
   ```

2. **Create & activate a venv**  
   ```bash
   python3 -m venv venv
   source venv/bin/activate    # Windows: venv\Scripts\activate
   ```

3. **Install requirements**  
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Running the Tests

### 1. Start the Flask API  
```bash
python -m app.main
```  
The server will listen on **localhost:8000**.

### 2. Test the `/predict` endpoint  
In a new terminal (with `venv` active):
```bash
python test_api.py
```  
- **Pass**: prints `✅ /predict endpoint works!`  
- **Fail**: assertion error with details.

### 3. Run batch scoring  
```bash
python batch.py --input test_data/all_customers.csv
```  
- Outputs:
  - `scored_customers.csv`  
  - `logs/batch_log.txt`

---

## 🔍 Interpreting Results

- **`scored_customers.csv`**  
  - Must include all original features plus two new columns:
    - `churn_probability` (float between 0–1)  
    - `churn_prediction` (`"Yes"`/`"No"`)
- **`logs/batch_log.txt`**  
  - Contains:
    - Total requests sent  
    - Number of failures (should be zero)  
    - Average churn probability (sanity check for extreme values)

---

## ✅ Checklist for a Passing Submission

- [ ] `python -m app.main` runs without errors.  
- [ ] `/predict` endpoint returns **200 OK** with both keys in the JSON.  
- [ ] `scored_customers.csv` is generated and correctly formatted.  
- [ ] `logs/batch_log.txt` records zero failures and reasonable average probability.  

---

*Happy grading!* 🚀
