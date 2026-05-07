# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Installation & Setup

#### 1. Activate Virtual Environment
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

#### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 3. Train the Model
```bash
python train_model.py
```

**Expected Output:**
```
========================================================================
CAR INSURANCE FRAUD DETECTION - TRAINING PIPELINE
========================================================================

[STEP 1] Loading dataset...
✓ Dataset loaded: 1000 rows, 33 columns
...
✓ TRAINING PIPELINE COMPLETED SUCCESSFULLY!
```

#### 4. Run the Web Application
```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`

### 💡 Making Your First Prediction

1. **Fill in Claim Details**
   - Policy Information (ID, State, Deductible, Premium)
   - Insured Details (Age, Incident Time)
   - Incident Details (Vehicles, Police Report, Witnesses)
   - Claim Amounts and Date

2. **Click "🔍 Predict Fraud"**

3. **View Results**
   - Fraud Probability (%)
   - Legitimacy Score
   - Risk Assessment

### 📊 Project Files

| File | Purpose |
|------|---------|
| `app.py` | Streamlit web interface |
| `train_model.py` | Model training script |
| `config.py` | Configuration settings |
| `utils.py` | Helper functions |
| `requirements.txt` | Python dependencies |
| `README.md` | Full documentation |

### 🔧 Configuration

Edit `config.py` to customize:
- Model parameters
- Feature constraints
- Streamlit settings
- Logging configuration

### 📝 Logs

- **Training logs**: `training.log`
- **Application logs**: Console output

### 🐛 Troubleshooting

**Model files not found?**
```bash
python train_model.py
```

**Dependency issues?**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Port already in use?**
```bash
streamlit run app.py --server.port 8502
```

### 📚 Learn More

- Full documentation: [README.md](README.md)
- Model details: See `README.md` > Model Details
- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md)

### 🆘 Support

1. Check logs for detailed error messages
2. Review documentation
3. Ensure all dependencies are installed
4. Verify dataset file exists

---

**Happy predicting! 🎉**
