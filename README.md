# FreshGuard AI
### Food Freshness Assessment and Spoilage Prediction

## Overview

FreshGuard AI is a machine learning-based project that explores two approaches to assessing food freshness: image analysis and environmental storage data.

The project is built around two independent models:

- **AgriFreshNET:** Uses food images to classify freshness into Fresh, Nearing Spoilage, and Spoiled categories.
- **IntelliStore:** Uses food type and storage conditions to predict whether food is Not Spoiled or Spoiled.

The vision-based model has been developed and evaluated. Environmental modelling and application development are part of the planned work.

## Model Architecture

| Component | AgriFreshNET | IntelliStore |
|---|---|---|
| Approach | Computer Vision | Machine Learning |
| Input | RGB food images | Temperature, humidity, storage duration and CO₂ |
| Dataset | AgriFreshNET | IntelliStore |
| Classification | 3 classes | 2 classes |
| Model | Custom CNN | Logistic Regression, Random Forest and XGBoost (planned) |

The two models perform separate prediction tasks. Multimodal fusion has not yet been implemented because the available datasets do not contain paired image and environmental observations.

## Datasets

**1. AgriFreshNET – Vision Dataset**

- 14,033 images in the final audited V5 dataset.
- 8 food types and 24 classes.
- Three freshness stages: Fresh, Semi-Fresh and Rotten.

The original dataset labels are mapped to Fresh, Nearing Spoilage and Spoiled for the project.

Source: [Mendeley Data – AgriFreshNET](https://data.mendeley.com/datasets/42m5tb7yv9/1)

**2. IntelliStore – Environmental Dataset**

- 250 observations covering 10 food types.
- Includes temperature, humidity, storage duration and CO₂ measurements.
- Contains a binary spoilage classification target.

This dataset is intended for the environmental modelling component.

Sources: [Research Publication](https://onlinelibrary.wiley.com/doi/10.1002/itl2.402) | [Dataset Repository](https://github.com/shivamsingha/aiot-food-storage/tree/main/datasets)

## Vision Model Development

The first implemented model is a custom Convolutional Neural Network (CNN) developed using PyTorch.

Before training, the AgriFreshNET dataset underwent auditing, exploratory data analysis and preprocessing. The final dataset contains 14,033 images divided into training, validation and test sets.

| Dataset Split | Images |
|---|---:|
| Training | 8,971 |
| Validation | 2,297 |
| Testing | 2,765 |
| **Total** | **14,033** |

The CNN uses four convolutional blocks with batch normalisation, ReLU activation and max pooling, followed by fully connected layers for 24-class classification.

The model was trained for 30 epochs, with the best checkpoint selected using validation Macro-F1.

### Test Results

The model was evaluated on 2,765 previously unseen test images.

| Metric | Score |
|---|---:|
| Accuracy | 87.34% |
| Macro Precision | 87.04% |
| Macro Recall | 86.77% |
| Macro F1-score | 86.66% |

The model correctly classified 2,415 test images. Evaluation also included confusion matrices, classification reports and misclassification analysis.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Image Processing | OpenCV, Pillow |
| Visualisation | Matplotlib, Seaborn |
| Deep Learning | PyTorch, Torchvision |
| Machine Learning | Scikit-learn, XGBoost (planned) |
| Development | Google Colab, Jupyter Notebook |
| Version Control | Git, GitHub |

## Repository Structure

```text
freshguard-ai/
│
├── app/
├── data/
├── models/
│   └── custom_cnn/
│       └── custom_cnn_best.pth
├── notebooks/
│   ├── 01_dataset_audit.ipynb
│   ├── 02_image_eda_2.ipynb
│   └── 03_image_preprocessing.ipynb
├── reports/
│   ├── audit/
│   ├── eda/
│   ├── figures/
│   └── metrics/
├── src/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

## Current Progress and Future Work

**Completed:**
- AgriFreshNET V5 dataset audit and integrity checks.
- Image exploratory data analysis.
- Image preprocessing.
- Custom CNN development and training.
- Test-set evaluation and performance reporting.

**Planned:**
- Evaluation of MobileNetV3 and EfficientNet-B0.
- Development of the IntelliStore environmental model.
- Model explainability using SHAP and permutation importance.
- Streamlit application for predictions and analytics.
- Exploration of multimodal learning using paired datasets.

## Disclaimer

FreshGuard AI is an educational and research project. Its predictions are based on available datasets and should not be treated as definitive food-safety assessments or substitutes for established food-safety guidelines and professional evaluation.

## Author

**Aadarsh Mishra**  
B.Tech Bioinformatics | Artificial Intelligence and Machine Learning

