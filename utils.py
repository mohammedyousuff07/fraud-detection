"""
Utility functions for Car Insurance Fraud Detection System

This module provides helper functions for data processing, model operations,
and prediction handling.

Author: AI/ML Project Team
Version: 1.0.0
"""

import os
import logging
from pathlib import Path
from typing import Tuple, Dict, Any, Optional

import pandas as pd
import numpy as np
import joblib

logger = logging.getLogger(__name__)


# ============================================================================
# FILE OPERATIONS
# ============================================================================

def load_model(model_path: str) -> Any:
    """
    Load a trained model from a pickle file.
    
    Args:
        model_path (str): Path to the model pickle file
        
    Returns:
        Any: Loaded model object
        
    Raises:
        FileNotFoundError: If model file doesn't exist
        Exception: If loading fails
    """
    try:
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model file not found: {model_path}")
        
        model = joblib.load(model_path)
        logger.info(f"✓ Model loaded from {model_path}")
        return model
        
    except Exception as e:
        logger.error(f"Failed to load model: {str(e)}")
        raise


def load_feature_names(features_path: str) -> list:
    """
    Load feature names from a pickle file.
    
    Args:
        features_path (str): Path to the feature names file
        
    Returns:
        list: List of feature names
        
    Raises:
        FileNotFoundError: If features file doesn't exist
        Exception: If loading fails
    """
    try:
        if not os.path.exists(features_path):
            raise FileNotFoundError(f"Features file not found: {features_path}")
        
        features = joblib.load(features_path)
        logger.info(f"✓ Features loaded from {features_path}")
        return features
        
    except Exception as e:
        logger.error(f"Failed to load features: {str(e)}")
        raise


def load_scaler(scaler_path: str) -> Any:
    """
    Load feature scaler from a pickle file.
    
    Args:
        scaler_path (str): Path to the scaler file
        
    Returns:
        Any: Loaded scaler object
        
    Raises:
        FileNotFoundError: If scaler file doesn't exist
        Exception: If loading fails
    """
    try:
        if not os.path.exists(scaler_path):
            raise FileNotFoundError(f"Scaler file not found: {scaler_path}")
        
        scaler = joblib.load(scaler_path)
        logger.info(f"✓ Scaler loaded from {scaler_path}")
        return scaler
        
    except Exception as e:
        logger.error(f"Failed to load scaler: {str(e)}")
        raise


def save_model(model: Any, model_path: str) -> bool:
    """
    Save a trained model to a pickle file.
    
    Args:
        model (Any): Model object to save
        model_path (str): Path where to save the model
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        joblib.dump(model, model_path)
        logger.info(f"✓ Model saved to {model_path}")
        return True
    except Exception as e:
        logger.error(f"Failed to save model: {str(e)}")
        return False


# ============================================================================
# DATA PROCESSING
# ============================================================================

def prepare_prediction_input(
    input_dict: Dict[str, Any],
    feature_names: list,
    policy_state: int = 0
) -> pd.DataFrame:
    """
    Prepare input data for model prediction.
    
    Args:
        input_dict (Dict): Dictionary of input features
        feature_names (list): List of expected feature names
        policy_state (int): Selected policy state
        
    Returns:
        pd.DataFrame: Processed input dataframe with correct feature order
    """
    try:
        # Convert to DataFrame
        input_df = pd.DataFrame([input_dict])
        
        # Handle policy_state one-hot encoding
        if policy_state in [1, 2, 3, 4]:
            input_df[f'policy_state_{policy_state}'] = 1
        
        # Create processed input with all required features
        processed_input = pd.DataFrame(columns=feature_names)
        for col in feature_names:
            if col in input_df.columns:
                processed_input[col] = input_df[col]
            else:
                processed_input[col] = 0
        
        # Ensure correct feature order
        processed_input = processed_input[feature_names]
        
        logger.info("✓ Input data prepared successfully")
        return processed_input
        
    except Exception as e:
        logger.error(f"Error preparing input: {str(e)}")
        raise


def validate_input_ranges(
    input_dict: Dict[str, Any],
    constraints: Dict[str, Tuple[float, float]]
) -> Tuple[bool, list]:
    """
    Validate input values against specified constraints.
    
    Args:
        input_dict (Dict): Dictionary of input values
        constraints (Dict): Dictionary of field names and (min, max) tuples
        
    Returns:
        Tuple[bool, list]: (validation_passed, error_messages)
    """
    errors = []
    
    for field, (min_val, max_val) in constraints.items():
        if field in input_dict:
            value = input_dict[field]
            if value < min_val or value > max_val:
                errors.append(
                    f"{field}: Value {value} out of range [{min_val}, {max_val}]"
                )
    
    if errors:
        logger.warning(f"Input validation failed: {errors}")
        return False, errors
    
    logger.info("✓ Input validation passed")
    return True, []


# ============================================================================
# PREDICTION ANALYSIS
# ============================================================================

def interpret_prediction(
    prediction: int,
    prediction_proba: np.ndarray,
    threshold: float = 0.5
) -> Dict[str, Any]:
    """
    Interpret model prediction with detailed analysis.
    
    Args:
        prediction (int): Model prediction (0 or 1)
        prediction_proba (np.ndarray): Prediction probabilities
        threshold (float): Fraud probability threshold
        
    Returns:
        Dict: Interpretation with status, probabilities, and recommendation
    """
    fraud_prob = prediction_proba[1]
    legitimate_prob = prediction_proba[0]
    
    interpretation = {
        "prediction": "Fraud" if prediction == 1 else "Legitimate",
        "fraud_probability": float(fraud_prob),
        "legitimate_probability": float(legitimate_prob),
        "risk_level": "HIGH" if fraud_prob > threshold else "LOW",
        "confidence": max(fraud_prob, legitimate_prob),
        "recommendation": (
            "Recommend manual review and investigation"
            if fraud_prob > threshold
            else "Standard processing can proceed"
        )
    }
    
    logger.info(f"Prediction interpreted: {interpretation['prediction']}")
    return interpretation


def format_probability(probability: float, decimals: int = 2) -> str:
    """
    Format probability as percentage string.
    
    Args:
        probability (float): Probability value (0-1)
        decimals (int): Number of decimal places
        
    Returns:
        str: Formatted percentage string
    """
    return f"{probability * 100:.{decimals}f}%"


# ============================================================================
# LOGGING AND REPORTING
# ============================================================================

def log_prediction(
    input_features: Dict[str, Any],
    prediction: str,
    probability: float
) -> None:
    """
    Log a prediction event for audit trail.
    
    Args:
        input_features (Dict): Input features used
        prediction (str): Prediction result
        probability (float): Prediction probability
    """
    logger.info(
        f"Prediction: {prediction} | "
        f"Probability: {probability:.4f} | "
        f"Features: {len(input_features)} input(s)"
    )


def get_model_info() -> Dict[str, Any]:
    """
    Get model information and specifications.
    
    Returns:
        Dict: Model information
    """
    return {
        "name": "Logistic Regression Fraud Detector",
        "version": "1.0.0",
        "type": "Binary Classification",
        "algorithm": "Logistic Regression",
        "class_balance": "SMOTE",
        "feature_scaling": "StandardScaler",
        "target_variable": "fraud_reported",
        "num_features": 14,
        "classes": ["Legitimate", "Fraud"]
    }


# ============================================================================
# DATA EXPLORATION
# ============================================================================

def load_dataset(dataset_path: str) -> pd.DataFrame:
    """
    Load the training dataset.
    
    Args:
        dataset_path (str): Path to the dataset CSV file
        
    Returns:
        pd.DataFrame: Loaded dataset
        
    Raises:
        FileNotFoundError: If dataset doesn't exist
        Exception: If loading fails
    """
    try:
        if not os.path.exists(dataset_path):
            raise FileNotFoundError(f"Dataset not found: {dataset_path}")
        
        df = pd.read_csv(dataset_path)
        logger.info(f"✓ Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
        return df
        
    except Exception as e:
        logger.error(f"Failed to load dataset: {str(e)}")
        raise


def get_dataset_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Get summary statistics of a dataset.
    
    Args:
        df (pd.DataFrame): Input dataframe
        
    Returns:
        Dict: Dataset summary
    """
    return {
        "shape": df.shape,
        "columns": list(df.columns),
        "dtypes": df.dtypes.to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "numeric_stats": df.describe().to_dict()
    }


# ============================================================================
# ERROR HANDLING
# ============================================================================

class ModelError(Exception):
    """Custom exception for model-related errors."""
    pass


class DataError(Exception):
    """Custom exception for data-related errors."""
    pass


class PredictionError(Exception):
    """Custom exception for prediction-related errors."""
    pass
