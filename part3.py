import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from aif360.datasets import CompasDataset
from aif360.metrics import BinaryLabelDatasetMetric, ClassificationMetric
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

# 1. Load the Data
# Note: You may need to manually download the compas-scores-two-years.csv 
# and place it in the aif360 data folder if the auto-download fails.
dataset_orig = CompasDataset(
    protected_attribute_names=['race'],
    privileged_classes=[['Caucasian']],  # Caucasian is the privileged group
    unprivileged_classes=[['African-American']], # African-American is unprivileged
    features_to_keep=['sex', 'age', 'age_cat', 'race', 'juv_fel_count', 'juv_misd_count', 'juv_other_count', 'priors_count', 'c_charge_degree', 'c_charge_desc', 'two_year_recid']
)

# Split into train/test
dataset_train, dataset_test = dataset_orig.split([0.7], shuffle=True)

# 2. Train a simple classifier (Logistic Regression) to mimic the risk scores
# We scale data first
scale_orig = StandardScaler()
X_train = scale_orig.fit_transform(dataset_train.features)
y_train = dataset_train.labels.ravel()

lmod = LogisticRegression()
lmod.fit(X_train, y_train)

# Predict
dataset_classified_test = dataset_test.copy(deepcopy=True)
X_test = scale_orig.transform(dataset_test.features)
dataset_classified_test.labels = lmod.predict(X_test).reshape(-1, 1)

# 3. Analyze Fairness Metrics
privileged_groups = [{'race': 1}] # Caucasian
unprivileged_groups = [{'race': 0}] # African-American

metric_transf_test = ClassificationMetric(
    dataset_test, 
    dataset_classified_test,
    unprivileged_groups=unprivileged_groups,
    privileged_groups=privileged_groups
)

fpr_priv = metric_transf_test.false_positive_rate(privileged=True)
fpr_unpriv = metric_transf_test.false_positive_rate(privileged=False)
disp_impact = metric_transf_test.disparate_impact()

print(f"False Positive Rate (Caucasian): {fpr_priv:.4f}")
print(f"False Positive Rate (African-American): {fpr_unpriv:.4f}")
print(f"Disparate Impact: {disp_impact:.4f}")

# 4. Visualization
groups = ['Caucasian', 'African-American']
fpr_scores = [fpr_priv, fpr_unpriv]

plt.bar(groups, fpr_scores, color=['blue', 'red'])
plt.title('Disparity in False Positive Rates (COMPAS Audit)')
plt.ylabel('False Positive Rate')
plt.show()