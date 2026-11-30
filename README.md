# FreshGuard AI

### Food Freshness Assessment and Spoilage Prediction

[![Live App](https://img.shields.io/badge/Streamlit-Live%20App-FF4B4B?logo=streamlit&logoColor=white)](https://freshguard-ai.streamlit.app/)

🚀 **[Try FreshGuard AI](https://freshguard-ai.streamlit.app/)**

## Overview

FreshGuard AI is a machine learning project that explores two ways of assessing food freshness: analysing food images and studying environmental storage conditions.

It consists of two independent models:

- **AgriFreshNET:** Analyses food images and classifies freshness into Fresh, Nearing Spoilage and Spoiled.
- **IntelliStore:** Uses food type and storage conditions to predict whether food is Spoiled or Not Spoiled.

Both models work independently, as the available datasets do not contain paired image and environmental observations.

## Models and Results

### 1. AgriFreshNET – Computer Vision

A custom CNN developed using PyTorch to classify 8 food types across 24 classes.

The final dataset contains 14,033 images.

| Metric | Test Result |
|---|---:|
| Accuracy | 87.34% |
| Macro Precision | 87.04% |
| Macro Recall | 86.77% |
| Macro F1-score | 86.66% |

The model correctly classified 2,415 out of 2,765 test images.

### 2. IntelliStore – Environmental Analysis

Uses temperature, humidity, CO₂, storage duration and food type to predict spoilage.

The dataset contains 250 observations across 10 food types. Multiple machine learning algorithms were evaluated, with Linear SVM selected as the leading model.

| Metric | Test Result |
|---|---:|
| Accuracy | 85.42% |
| Precision | 85.71% |
| Recall | 81.82% |
| F1-score | 83.72% |
| ROC-AUC | 0.9126 |

The model correctly classified 41 out of 48 test observations.

## Streamlit Application

FreshGuard AI is deployed on Streamlit Community Cloud.

The application includes:

- Individual prediction pages for both models.
- Model performance and dataset analytics.
- Batch analysis using CSV files.
- Downloadable prediction results.
- A technical research report in PDF format.

**[Open the Live Application](https://freshguard-ai.streamlit.app/)**

## Technology Stack

Python, PyTorch, Scikit-learn, XGBoost, Pandas, NumPy, Streamlit, Plotly and ReportLab.

## Repository Structure

```text
freshguard-ai/
├── app/
│   ├── Home.py
│   └── pages/
├── data/
├── models/
├── notebooks/
├── reports/
├── src/
├── tests/
├── intellistore_svm.pkl
├── requirements.txt
└── README.md
```

## Future Scope

- Experimenting with additional deep learning architectures such as MobileNetV3 and EfficientNet-B0.
- Testing IntelliStore on larger and more diverse datasets.
- Exploring real-time IoT sensor integration.
- Investigating multimodal learning using paired datasets.

## Disclaimer

FreshGuard AI is an educational and research project. Its predictions are based on the available datasets and should not be treated as definitive food-safety assessments.

## Author

**Aadarsh Mishra**  
Bioinformatics | Artificial Intelligence and Machine Learning

