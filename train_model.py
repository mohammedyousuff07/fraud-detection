"""
Car Insurance Fraud Detection - Model Training Pipeline

This module implements a complete machine learning pipeline for training and evaluating
a fraud detection model. It includes data loading, preprocessing, model training, 
evaluation, and artifact serialization.

Author: AI/ML Project Team
Version: 1.0.0
Date: 2026
"""

import pandas as pd
import numpy as np
import logging
import sys
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix, roc_auc_score
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE
import joblib

# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('training.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

logger.info("=" * 70)
logger.info("CAR INSURANCE FRAUD DETECTION - TRAINING PIPELINE")
logger.info("=" * 70)

# ============================================================================
# STEP 1: LOAD AND EXPLORE DATA
# ============================================================================
logger.info("\n[STEP 1] Loading dataset...")
try:
    df = pd.read_csv("car_insurance_fraud_dataset.csv")
    logger.info(f"✓ Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    
    logger.info("\nDataset Info:")
    logger.info(f"  - Columns: {df.columns.tolist()}")
    logger.info(f"\nMissing Values:\n{df.isnull().sum()}")
except FileNotFoundError:
    logger.error("❌ Dataset file not found: car_insurance_fraud_dataset.csv")
    sys.exit(1)
except Exception as e:
    logger.error(f"❌ Error loading dataset: {str(e)}")
    sys.exit(1)

# ============================================================================
# STEP 2: DATA PREPROCESSING
# ============================================================================
logger.info("\n[STEP 2] Preprocessing data...")

try:
    # Ensure target is present
    df = df.dropna(subset=['fraud_reported'])
    
    # Handle missing values for police_reported
    df['police_reported'] = df['police_reported'].fillna(df['police_reported'].median())
    
    # Date Processing
    df['incident_date'] = pd.to_datetime(df['incident_date'], errors='coerce')
    df['day'] = df['incident_date'].dt.day.fillna(df['incident_date'].dt.day.mode()[0]).astype(int)
    df['month'] = df['incident_date'].dt.month.fillna(df['incident_date'].dt.month.mode()[0]).astype(int)
    df['year'] = df['incident_date'].dt.year.fillna(df['incident_date'].dt.year.mode()[0]).astype(int)
    df = df.drop('incident_date', axis=1)
    
    # One-hot encode categorical features
    df_encoded = pd.get_dummies(df, drop_first=True)
    
    logger.info("✓ Data preprocessing complete")
    logger.info(f"  - Final shape: {df_encoded.shape}")
except Exception as e:
    logger.error(f"❌ Error during preprocessing: {str(e)}")
    sys.exit(1)

# ============================================================================
# STEP 3: FEATURE ENGINEERING & PREPARATION
# ============================================================================
logger.info("\n[STEP 3] Preparing features...")

try:
    # Separate features and target
    X = df_encoded.drop('fraud_reported', axis=1)
    y = df_encoded['fraud_reported']
    
    feature_names = X.columns.tolist()
    logger.info(f"✓ Features prepared: {len(feature_names)} features")
    logger.info(f"  - Target distribution:")
    logger.info(f"    Legitimate (0): {(y == 0).sum()} ({(y == 0).sum()/len(y)*100:.1f}%)")
    logger.info(f"    Fraudulent (1): {(y == 1).sum()} ({(y == 1).sum()/len(y)*100:.1f}%)")
except Exception as e:
    logger.error(f"❌ Error during feature preparation: {str(e)}")
    sys.exit(1)

# ============================================================================
# STEP 4: TRAIN-TEST SPLIT
# ============================================================================
logger.info("\n[STEP 4] Splitting data...")

try:
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )
    
    logger.info(f"✓ Train-test split complete:")
    logger.info(f"  - Training set: {X_train.shape[0]} samples")
    logger.info(f"  - Test set: {X_test.shape[0]} samples")
except Exception as e:
    logger.error(f"❌ Error during train-test split: {str(e)}")
    sys.exit(1)

# ============================================================================
# STEP 5: HANDLE CLASS IMBALANCE WITH SMOTE
# ============================================================================
logger.info("\n[STEP 5] Applying SMOTE for class balancing...")

try:
    smote = SMOTE(random_state=42, k_neighbors=5)
    X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)
    
    logger.info(f"✓ SMOTE resampling complete:")
    logger.info(f"  - Original training distribution:")
    logger.info(f"    {(y_train == 0).sum()} legitimate, {(y_train == 1).sum()} fraudulent")
    logger.info(f"  - Resampled training distribution:")
    logger.info(f"    {(y_train_smote == 0).sum()} legitimate, {(y_train_smote == 1).sum()} fraudulent")
except Exception as e:
    logger.error(f"❌ Error during SMOTE resampling: {str(e)}")
    sys.exit(1)

# ============================================================================
# STEP 6: FEATURE SCALING
# ============================================================================
logger.info("\n[STEP 6] Scaling features...")

try:
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train_smote)
    X_test_scaled = scaler.transform(X_test)
    
    logger.info("✓ Features scaled using StandardScaler")
except Exception as e:
    logger.error(f"❌ Error during feature scaling: {str(e)}")
    sys.exit(1)

# ============================================================================
# STEP 7: MODEL TRAINING
# ============================================================================
logger.info("\n[STEP 7] Training Logistic Regression model...")

try:
    model = LogisticRegression(
        random_state=42,
        max_iter=1000,
        solver='lbfgs',
        class_weight='balanced'
    )
    
    model.fit(X_train_scaled, y_train_smote)
    logger.info("✓ Model training complete")
except Exception as e:
    logger.error(f"❌ Error during model training: {str(e)}")
    sys.exit(1)

# ============================================================================
# STEP 8: MODEL EVALUATION
# ============================================================================
logger.info("\n[STEP 8] Evaluating model...")

try:
    y_pred = model.predict(X_test_scaled)
    y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
    
    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_pred_proba)
    conf_matrix = confusion_matrix(y_test, y_pred)
    
    logger.info(f"✓ Model evaluation complete:")
    logger.info(f"\n  Accuracy: {accuracy:.4f}")
    logger.info(f"  ROC-AUC Score: {roc_auc:.4f}")
    logger.info(f"\n  Confusion Matrix:")
    logger.info(f"    True Negatives: {conf_matrix[0, 0]}")
    logger.info(f"    False Positives: {conf_matrix[0, 1]}")
    logger.info(f"    False Negatives: {conf_matrix[1, 0]}")
    logger.info(f"    True Positives: {conf_matrix[1, 1]}")
    logger.info(f"\n  Classification Report:")
    logger.info(f"\n{classification_report(y_test, y_pred, target_names=['Legitimate', 'Fraudulent'])}")
except Exception as e:
    logger.error(f"❌ Error during model evaluation: {str(e)}")
    sys.exit(1)

# ============================================================================
# STEP 9: SAVE MODEL AND ARTIFACTS
# ============================================================================
logger.info("\n[STEP 9] Saving model and artifacts...")

try:
    joblib.dump(model, 'fraud_detection_model.pkl')
    joblib.dump(feature_names, 'feature_names.pkl')
    joblib.dump(scaler, 'feature_scaler.pkl')
    
    logger.info("✓ Model artifacts saved:")
    logger.info("  - fraud_detection_model.pkl")
    logger.info("  - feature_names.pkl")
    logger.info("  - feature_scaler.pkl")
except Exception as e:
    logger.error(f"❌ Error saving model artifacts: {str(e)}")
    sys.exit(1)

# ============================================================================
# STEP 10: FEATURE IMPORTANCE
# ============================================================================
logger.info("\n[STEP 10] Analyzing feature importance...")

try:
    feature_importance = pd.DataFrame({
        'feature': feature_names,
        'coefficient': model.coef_[0]
    }).sort_values('coefficient', key=abs, ascending=False)
    
    logger.info("\nTop 10 Most Important Features:")
    logger.info(f"\n{feature_importance.head(10).to_string(index=False)}")
except Exception as e:
    logger.error(f"❌ Error during feature importance analysis: {str(e)}")

# ============================================================================
# COMPLETION
# ============================================================================
logger.info("\n" + "=" * 70)
logger.info("✓ TRAINING PIPELINE COMPLETED SUCCESSFULLY!")
logger.info("=" * 70)
logger.info("\nReady to use with Streamlit app!")
logger.info("Run: python -m streamlit run app.py")
