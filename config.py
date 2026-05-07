"""
Configuration module for Car Insurance Fraud Detection System

This module contains all configuration constants and settings used throughout
the application, including model parameters, file paths, and UI settings.

Author: AI/ML Project Team
Version: 1.0.0
"""

import os
from pathlib import Path

# ============================================================================
# PROJECT DIRECTORIES
# ============================================================================
PROJECT_ROOT = Path(__file__).parent.absolute()
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models"
LOGS_DIR = PROJECT_ROOT / "logs"

# ============================================================================
# MODEL CONFIGURATION
# ============================================================================
MODEL_NAME = "fraud_detection_model.pkl"
FEATURE_NAMES_FILE = "feature_names.pkl"
SCALER_FILE = "feature_scaler.pkl"

MODEL_PATH = PROJECT_ROOT / MODEL_NAME
FEATURES_PATH = PROJECT_ROOT / FEATURE_NAMES_FILE
SCALER_PATH = PROJECT_ROOT / SCALER_FILE

# ============================================================================
# DATA CONFIGURATION
# ============================================================================
DATASET_FILE = "car_insurance_fraud_dataset.csv"
DATASET_PATH = PROJECT_ROOT / DATASET_FILE

TEST_SIZE = 0.3
RANDOM_STATE = 42
STRATIFY_TARGET = True

# ============================================================================
# LOGISTIC REGRESSION PARAMETERS
# ============================================================================
LR_PARAMS = {
    "random_state": 42,
    "max_iter": 1000,
    "solver": "lbfgs",
    "class_weight": "balanced"
}

# ============================================================================
# SMOTE PARAMETERS
# ============================================================================
SMOTE_PARAMS = {
    "random_state": 42,
    "k_neighbors": 5
}

# ============================================================================
# FEATURE CONSTRAINTS
# ============================================================================
POLICY_ID_MIN = 100000
POLICY_ID_MAX = 103000
POLICY_ID_DEFAULT = 100000

POLICY_DEDUCTIBLE_MIN = 300
POLICY_DEDUCTIBLE_MAX = 700
POLICY_DEDUCTIBLE_DEFAULT = 500

POLICY_PREMIUM_MIN = 400.0
POLICY_PREMIUM_MAX = 2100.0
POLICY_PREMIUM_DEFAULT = 1250.0

INSURED_AGE_MIN = 18
INSURED_AGE_MAX = 70
INSURED_AGE_DEFAULT = 35

INCIDENT_HOUR_MIN = 0
INCIDENT_HOUR_MAX = 23
INCIDENT_HOUR_DEFAULT = 12

VEHICLES_INVOLVED_MIN = 1
VEHICLES_INVOLVED_MAX = 4
VEHICLES_INVOLVED_DEFAULT = 2

WITNESSES_MIN = 0
WITNESSES_MAX = 5
WITNESSES_DEFAULT = 1

CLAIM_AMOUNT_MIN = 1000.0
CLAIM_AMOUNT_MAX = 30000.0
CLAIM_AMOUNT_DEFAULT = 15000.0

POLICY_STATES = {
    0: "State 0",
    1: "State 1",
    2: "State 2",
    3: "State 3",
    4: "State 4"
}

# ============================================================================
# STREAMLIT CONFIGURATION
# ============================================================================
STREAMLIT_PAGE_TITLE = "Insurance Fraud Detection"
STREAMLIT_PAGE_ICON = "🚗"
STREAMLIT_LAYOUT = "wide"
STREAMLIT_THEME = "light"

# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================
LOG_FILE = "training.log"
LOG_LEVEL = "INFO"
LOG_FORMAT = '%(asctime)s - %(levelname)s - %(message)s'
LOG_DATE_FORMAT = '%Y-%m-%d %H:%M:%S'

# ============================================================================
# PREDICTION THRESHOLDS
# ============================================================================
FRAUD_PROBABILITY_THRESHOLD = 0.5  # 50% threshold for fraud classification

# ============================================================================
# UI TEXT AND MESSAGES
# ============================================================================
APP_TITLE = "🚗 Insurance Fraud Detection System"
APP_SUBTITLE = "Advanced ML-powered platform for identifying fraudulent claims"

ERROR_MODEL_NOT_FOUND = (
    "❌ **Model files not found!**\n\n"
    "Please run the training script first:\n"
    "`python train_model.py`"
)

ERROR_PREDICTION_FAILED = "❌ Error during prediction: {}"

SUCCESS_PREDICTION = "✅ Claim Appears Legitimate"
WARNING_PREDICTION = "🚨 High Fraud Risk Detected"

# ============================================================================
# FEATURE DESCRIPTIONS
# ============================================================================
FEATURE_DESCRIPTIONS = {
    "policy_id+1": "Unique policy identifier",
    "policy_state_1": "Policy issued in State 1",
    "policy_state_2": "Policy issued in State 2",
    "policy_state_3": "Policy issued in State 3",
    "policy_state_4": "Policy issued in State 4",
    "policy_deductible": "Deductible amount in dollars",
    "policy_annual_premium": "Annual premium payment",
    "insured_age": "Age of the policyholder",
    "incident_hour_of_the_day": "Hour when the incident occurred",
    "number_of_vehicles_involved": "Number of vehicles in the incident",
    "police_reported": "Whether the incident was reported to police",
    "witnesses": "Number of witnesses to the incident",
    "claim_amount": "Claimed amount in dollars",
    "total_claim_amount": "Total amount for all claims",
}

# ============================================================================
# PERFORMANCE METRICS THRESHOLDS
# ============================================================================
ACCURACY_THRESHOLD = 0.90
ROCAUC_THRESHOLD = 0.85

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def ensure_directories_exist():
    """Create required directories if they don't exist."""
    for directory in [DATA_DIR, MODELS_DIR, LOGS_DIR]:
        directory.mkdir(parents=True, exist_ok=True)


def get_model_paths():
    """Get all model-related file paths."""
    return {
        "model": MODEL_PATH,
        "features": FEATURES_PATH,
        "scaler": SCALER_PATH
    }


def get_all_config():
    """Return all configuration as a dictionary."""
    return {
        "project_root": str(PROJECT_ROOT),
        "model": MODEL_PATH,
        "features": FEATURES_PATH,
        "scaler": SCALER_PATH,
        "dataset": DATASET_PATH,
        "test_size": TEST_SIZE,
        "random_state": RANDOM_STATE,
    }
