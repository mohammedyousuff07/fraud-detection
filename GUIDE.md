# � Quick Start Guide - Insurance Fraud Detection

Everything you need to know in 5 minutes!

---

## Table of Contents
1. [What is This?](#what-is-this)
2. [Install](#install)
3. [Train Model](#train-model)
4. [Run App](#run-app)
5. [Make Prediction](#make-prediction)
6. [Troubleshooting](#troubleshooting)

---

## What is This?

AI system that automatically detects **fraudulent insurance claims**. You enter claim details → System predicts if it's fraud → Get probability score.

---

## Install

### 1. Get Python
Download from https://www.python.org/downloads/ (Python 3.8+)  
**Windows**: Check "Add Python to PATH" during install

### 2. Open Command Prompt
```
Windows: Press Win + R, type "cmd"
Mac: Open Terminal
```

### 3. Navigate to Project
```bash
cd C:\Users\YourName\Desktop\aiml
```

### 4. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate # Mac/Linux
```
✅ You should see `(venv)` in your terminal

### 5. Install Dependencies
```bash

```
Wait 2-5 minutes for everything to ipip install -r requirements.txtnstall.

---

## Train Model

Run this **ONE TIME** to teach the AI:

```bash
python train_model.py
```

You'll see progress like:
```
[STEP 1] Loading dataset... ✓
[STEP 2] Preprocessing data... ✓
...
[STEP 10] Analyzing feature importance... ✓
TRAINING PIPELINE COMPLETED SUCCESSFULLY!
```

**Wait for it to finish!** Creates 3 files (model.pkl, features.pkl, scaler.pkl)

---

## Run App

```bash
streamlit run app.py
```

✅ App opens automatically at **http://localhost:8501**

---

## Make Prediction

### 1. Fill in the Form
- **Policy Details**: ID, State, Deductible, Premium
- **Insured Details**: Age, Incident Time
- **Incident Details**: Vehicles, Police Report, Witnesses
- **Claim Details**: Amounts and Date

### 2. Click "🔍 Predict Fraud"

### 3. View Results

**Green Box** (✅) = Legitimate  
**Red Box** (🚨) = Fraud Likely

| Fraud % | Decision |
|---------|----------|
| < 30% | Approve |
| 30-70% | Review |
| > 70% | Investigate |

---

## Troubleshooting

### Error: "python: command not found"
**Fix**: Install Python from https://www.python.org/downloads/

### Error: "No module named streamlit"
**Fix**: 
```bash
pip install -r requirements.txt
```

### Error: "Model files not found"
**Fix**: 
```bash
python train_model.py
```

### Error: "Port 8501 is already in use"
**Fix**: 
```bash
streamlit run app.py --server.port 8502
```

### Don't see (venv) in terminal?
**Fix**:
```bash
venv\Scripts\activate    # Windows
source venv/bin/activate # Mac/Linux
```

---

## Quick Commands

```bash
# Setup (one time)
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Train (one time)
python train_model.py

# Run (every time you want to use)
streamlit run app.py

# Stop app
Ctrl + C

# Exit virtual environment
deactivate
```

---

## Files Quick Ref

| File | What It Does |
|------|-------------|
| `app.py` | Web interface |
| `train_model.py` | Trains AI model |
| `config.py` | Settings |
| `car_insurance_fraud_dataset.csv` | Training data |
| `fraud_detection_model.pkl` | Trained model (created after training) |

---

## FAQ

**Q: Do I need coding skills?**  
A: No! Just follow the steps.

**Q: How accurate is it?**  
A: 90%+ accurate, but always use human judgment too.

**Q: Can I use my own data?**  
A: Yes, but must match the same format.

**Q: How often retrain?**  
A: Monthly or when you have new data.

**Q: Can I deploy online?**  
A: Yes, see README.md for details.

---

## Still Stuck?

1. Check troubleshooting above
2. Google the error message
3. Check `training.log` file for details
4. Read full README.md for advanced help

---

**You're all set! Enjoy! 🎉**
