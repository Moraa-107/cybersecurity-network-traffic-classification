# What changed from the original Colab notebook

The original notebook is kept unchanged in `notebooks/original_colab_notebook.ipynb`.
The new notebook `cybersecurity_traffic_classification.ipynb` fixes the following issues.

| # | Issue in the original | Fix |
|---|---|---|
| 1 | Colab-only code (`google.colab.files.upload`, `/content/...`, `!pip install`) | Relative paths (`../data/cybersecurity.csv`) – runs anywhere |
| 2 | Data loaded 6+ times and the same cleaning/encoding repeated | Load once, clean once |
| 3 | `StandardScaler` fitted on the **whole** dataset before any split (data leakage in that section) | Scaling/encoding only inside a `Pipeline`, fitted on training data |
| 4 | Models used different splits (test 0.3/rs 0, 0.2/rs 42, 0.2/rs 2023) and different features (Decision Tree used extra URL/UA features) | One stratified split, same features for every model |
| 5 | The best model was computed by F1 but **`svm_model` was always saved** (Logistic Regression and SVM were tied at F1 ≈ 0.049 anyway) | The saved model is `pipelines[best_model_name]`, selected automatically |
| 6 | Model chosen by test-set scores | Selected by 5-fold CV on the training set, test set used once |
| 7 | 96% accuracy hid ~2.5% recall (imbalanced data) | Added baseline, class weights, precision/recall/F1, confusion matrix |
| 8 | Gradio returned a bare number | Returns "ATTACK" / "BENIGN"; also available as `src/app.py` |
| 9 | Outlier cells on the already-scaled binary column `is_common_dst_port` (not meaningful) | Removed from the clean notebook (still in the original) |
| 10 | Few saved figures | All figures saved to `results/` |
