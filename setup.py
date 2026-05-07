"""
Setup configuration for Car Insurance Fraud Detection System

This file enables the project to be installed as a Python package.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="car-insurance-fraud-detection",
    version="1.0.0",
    author="AI/ML Project Team",
    author_email="team@example.com",
    description="Machine learning system for detecting fraudulent car insurance claims",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/aiml",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Web Environment",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: MIT License",
        "Natural Language :: English",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Office/Business :: Financial",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.8",
    install_requires=[
        "streamlit>=1.28.1",
        "pandas>=2.1.3",
        "numpy>=1.24.3",
        "scikit-learn>=1.3.2",
        "imbalanced-learn>=0.11.0",
        "joblib>=1.3.2",
        "matplotlib>=3.8.2",
        "seaborn>=0.13.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "black>=23.12.1",
            "flake8>=6.1.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "train-fraud-detector=train_model:main",
        ],
    },
    include_package_data=True,
    keywords="fraud detection machine learning insurance classification",
)
