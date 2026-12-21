# Cybersecurity Network Traffic Classification

A machine-learning project that classifies network connections as **benign** or **attack**, built as a university Data Science project (developed in Google Colab over the semester, then organised for GitHub).

## Project Overview
- **Task:** binary classification (`label`: 0 = benign, 1 = attack).
- **Data:** 10,000 network connections, 13 columns (ports, protocol, bytes sent/received, user-agent, URL, attack type…). Only **4% are attacks (400 rows)** → a strongly imbalanced problem.
- **Models compared:** Gaussian Naive Bayes, Decision Tree, Logistic Regression, Linear SVM, Random Forest.
- **Deployment:** the selected model is saved with `joblib` and served by a small Gradio web app.

## Key Findings
1. **Accuracy is misleading.** Logistic Regression and Linear SVM with default settings reach **96.1% accuracy** but only **2.5% recall** – they basically predict "benign" for everything (a baseline that always says "benign" scores 96%).
2. **Class imbalance must be handled.** `class_weight="balanced"` raises recall for the linear models to ~62%, but precision stays very low (~5%).
3. **Random Forest was the best model** by cross-validated F1 (selected using the training set only, then tested once).

### Results on the held-out test set (2,000 rows, 80 attacks)
| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| **Random Forest** | 0.967 | 0.675 | 0.338 | **0.450** |
| Decision Tree | 0.888 | 0.153 | 0.400 | 0.222 |
| Logistic Regression | 0.556 | 0.055 | 0.625 | 0.101 |
| Linear SVM | 0.552 | 0.055 | 0.625 | 0.100 |
| Gaussian Naive Bayes | 0.947 | 0.094 | 0.038 | 0.054 |

5-fold cross-validation F1 on the training set (used for model selection): Random Forest 0.460 ± 0.042, Decision Tree 0.265, Linear SVM 0.111, Logistic Regression 0.109, Naive Bayes 0.080.

![Model comparison](results/09_model_comparison.png)
![Confusion matrix](results/10_confusion_matrix.png)

> **Honest limitation:** with only ~80 attacks in the test set, scores move noticeably between splits, and the six basic network features carry limited signal. Better data (flow duration, packet counts, payload features) would be the next step.

## Methodology
1. **EDA** – class balance, attack types, top source IPs, byte distributions (log scale), correlation heatmap.
2. **Cleaning & feature engineering** – missing URLs kept as a `has_url` signal, time features, `total_bytes`, `bytes_ratio`, common-port flag.
3. **Chi-square feature check** on the model features.
4. **Single stratified 80/20 split** shared by all models.
5. **Preprocessing inside a scikit-learn `Pipeline`** (StandardScaler + OneHotEncoder fitted on training data only → no data leakage).
6. **Model selection** with 5-fold stratified CV on the training set, then one final test evaluation.
7. **Deployment** – saved Pipeline + Gradio app.

## Repository Structure
```
├── data/cybersecurity.csv
├── notebooks/
│   ├── cybersecurity_traffic_classification.ipynb   # clean, runnable notebook (with outputs)
│   └── original_colab_notebook.ipynb                # original Colab work, unchanged
├── src/app.py                                       # Gradio demo
├── models/best_model.joblib                         # selected model (Random Forest pipeline)
├── results/                                         # figures and metric tables (CSV)
├── docs/                                            # change log & presentation Q&A
└── requirements.txt
```

## How to Run
```bash
git clone https://github.com/Moraa-107/cybersecurity-network-traffic-classification.git
cd cybersecurity-network-traffic-classification
pip install -r requirements.txt

# 1) Re-run the analysis
cd notebooks && jupyter notebook cybersecurity_traffic_classification.ipynb

# 2) Launch the demo (from the repository root)
python src/app.py
```
The notebook uses relative paths and needs no Google Colab or Google Drive.

## Technologies
Python · Pandas · NumPy · Matplotlib · Seaborn · scikit-learn · Joblib · Gradio

## Project Timeline
- Semester start → development in Google Colab (data exploration, visualisation, preprocessing, first models).
- Final phase → notebook refactoring, fair model comparison, model selection fix, deployment, and this repository.

*(The exact Colab history is available in the original notebook's Revision History.)*

## Authors
- Omar Khaled
- Shams Eldeen Mohamed
- Jana Mohamed
- Mariam Nasr
- Karema Abdelaziz
- Jomana Ahmed
