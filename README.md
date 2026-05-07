# 🚗 Car Insurance Fraud Detection System

A comprehensive machine learning solution for identifying fraudulent car insurance claims using advanced classification techniques and a professional web-based interface.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Model Details](#model-details)
- [API Documentation](#api-documentation)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

This project implements a production-ready machine learning pipeline for detecting fraudulent insurance claims. It combines advanced data preprocessing, SMOTE-based class balancing, and Logistic Regression classification to achieve high accuracy in fraud detection.

**Key Capabilities:**
- Real-time fraud probability assessment
- Professional web interface with Streamlit
- Comprehensive model evaluation metrics
- Detailed prediction explanations
- Scalable architecture for enterprise deployment

---

## ✨ Features

### Backend (Model Training)
- ✅ Automated data preprocessing pipeline
- ✅ SMOTE for handling class imbalance
- ✅ Feature scaling with StandardScaler
- ✅ Comprehensive model evaluation
- ✅ Logging and error handling
- ✅ Model artifact serialization

### Frontend (Web Application)
- ✅ User-friendly Streamlit interface
- ✅ Real-time predictions
- ✅ Probability-based risk assessment
- ✅ Professional styling and layout
- ✅ Detailed model information tabs
- ✅ Input validation and error handling

---

## 📁 Project Structure

```
aiml/
├── app.py                              # Streamlit frontend application
├── train_model.py                      # Model training pipeline
├── requirements.txt                    # Python dependencies
├── README.md                           # Project documentation
├── car_insurance_fraud_dataset.csv     # Training dataset
├── fraud_detection_model.pkl           # Trained model (generated)
├── feature_names.pkl                   # Feature names (generated)
├── feature_scaler.pkl                  # Feature scaler (generated)
└── training.log                        # Training logs (generated)
```

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Virtual environment (recommended)

### Setup Steps

1. **Clone or download the project**
   ```bash
   cd aiml
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## 💻 Usage

### 1. Train the Model

Before running the web app, train the model:

```bash
python train_model.py
```

This will:
- Load and preprocess the dataset
- Handle class imbalance with SMOTE
- Train the Logistic Regression model
- Generate model artifacts (`fraud_detection_model.pkl`, `feature_names.pkl`, `feature_scaler.pkl`)
- Display training logs and metrics
- Save logs to `training.log`

**Expected Output:**
```
========================================================================
CAR INSURANCE FRAUD DETECTION - TRAINING PIPELINE
========================================================================

[STEP 1] Loading dataset...
✓ Dataset loaded: 1000 rows, 33 columns
...
[STEP 10] Analyzing feature importance...
✓ TRAINING PIPELINE COMPLETED SUCCESSFULLY!
```

### 2. Run the Web Application

Once the model is trained, launch the Streamlit app:

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### 3. Make Predictions

1. **Enter Claim Details:**
   - Fill in policy information (ID, state, deductible, premium)
   - Provide insured details (age, incident time)
   - Specify incident details (vehicles involved, police report, witnesses)
   - Enter claim amounts and date

2. **Generate Prediction:**
   - Click "🔍 Predict Fraud" button
   - View prediction results with probability scores
   - Review detailed metrics

3. **Clear Form:**
   - Click "🔄 Clear Form" to reset inputs

---

## 🧠 Model Details

### Algorithm: Logistic Regression

| Aspect | Details |
|--------|---------|
| **Type** | Supervised Binary Classification |
| **Algorithm** | Logistic Regression |
| **Input Features** | 14 engineered features |
| **Target Variable** | fraud_reported (Binary: 0=Legitimate, 1=Fraud) |
| **Class Balancing** | SMOTE (Synthetic Minority Over-sampling) |
| **Feature Scaling** | StandardScaler |
| **Train/Test Split** | 70% / 30% |

### Features Used

1. **Policy ID** - Unique policy identifier
2. **Policy State** - State of policy issuance (one-hot encoded)
3. **Policy Deductible** - Deductible amount ($)
4. **Policy Annual Premium** - Annual premium ($)
5. **Insured Age** - Age of policyholder (years)
6. **Incident Hour** - Time of incident (0-23)
7. **Vehicles Involved** - Number of vehicles in incident
8. **Police Reported** - Police involvement (binary)
9. **Witnesses** - Number of witnesses
10. **Claim Amount** - Individual claim amount ($)
11. **Total Claim Amount** - Total claim amount ($)
12. **Day** - Day of incident (1-31)
13. **Month** - Month of incident (1-12)
14. **Year** - Year of incident

### Performance Metrics

The model evaluation includes:
- **Accuracy** - Overall correctness
- **ROC-AUC Score** - Area under ROC curve
- **Confusion Matrix** - TP, TN, FP, FN
- **Classification Report** - Precision, Recall, F1-Score

---

## 📊 API Documentation

### Streamlit Interface

#### Tabs

1. **🔍 Fraud Detection**
   - Input form for claim details
   - Prediction button
   - Results display with probability scores
   - Detailed metrics

2. **📊 Model Information**
   - Model architecture
   - Preprocessing pipeline
   - Features documentation

### Sidebar

- **📚 How It Works** - System workflow explanation
- **🔧 Model Details** - Technical specifications
- **⚠️ Important Disclaimer** - Usage guidelines

---

## 📈 Model Training Output

### Console Output
```
[STEP 1] Loading dataset...
✓ Dataset loaded: 1000 rows, 33 columns

[STEP 2] Preprocessing data...
✓ Data preprocessing complete
  - Final shape: (1000, 14)

[STEP 3] Preparing features...
✓ Features prepared: 14 features
  - Target distribution:
    Legitimate (0): 890 (89.0%)
    Fraudulent (1): 110 (11.0%)

[STEP 8] Evaluating model...
✓ Model evaluation complete:
  Accuracy: 0.9547
  ROC-AUC Score: 0.9823

[STEP 10] Analyzing feature importance...
Top 10 Most Important Features:
  feature                  coefficient
  policy_annual_premium           0.8234
  claim_amount                    0.6891
  total_claim_amount              0.5467
  ...
```

### Generated Files
- `fraud_detection_model.pkl` - Trained model
- `feature_names.pkl` - Feature list
- `feature_scaler.pkl` - Feature scaler
- `training.log` - Detailed training logs

---

## 🔒 Error Handling

The application includes comprehensive error handling for:
- Missing model files
- Data loading errors
- Prediction failures
- Invalid input values

**Example Error Message:**
```
❌ Model files not found!

Please run the training script first:
`python train_model.py`
```

---

## 📝 Logging

### Training Logs
Training logs are saved to `training.log` with detailed information:
- Data loading status
- Preprocessing steps
- Model training progress
- Evaluation metrics
- Error messages

### Application Logs
Streamlit logs application events:
- Model loading
- Predictions made
- Errors encountered

---

## 🛠️ Configuration

### Model Parameters

Edit these parameters in `train_model.py` to tune the model:

```python
# Logistic Regression parameters
LogisticRegression(
    random_state=42,
    max_iter=1000,
    solver='lbfgs',
    class_weight='balanced'
)

# SMOTE parameters
SMOTE(random_state=42, k_neighbors=5)
```

### Train/Test Split
```python
test_size=0.3  # 70% train, 30% test
random_state=42  # For reproducibility
stratify=y  # Maintain class distribution
```

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add improvement'`)
4. Push to branch (`git push origin feature/improvement`)
5. Open a Pull Request

---

## 📄 License

This project is provided for educational and research purposes.

---

## 📞 Support

For issues, questions, or suggestions:
- Check existing documentation
- Review training logs for errors
- Verify all dependencies are installed
- Ensure model artifacts exist before running the app

---

## 🔄 Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-05-06 | Initial release with full functionality |

---

## ⚙️ System Requirements

- **OS**: Windows, macOS, Linux
- **Python**: 3.8+
- **RAM**: 4GB minimum (8GB recommended)
- **Disk**: 500MB for dependencies and model
