import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from collections import Counter
from imblearn.over_sampling import SMOTE

# 1. Generate an imbalanced dataset
X, y = make_classification(
    n_samples=1000,
    n_features=5,
    n_informative=3,
    n_redundant=0,
    n_classes=2,
    weights=[0.90, 0.10],
    random_state=42
)

# 2. Check class distribution before SMOTE
print("Before SMOTE:")
print(Counter(y))

# 3. Apply SMOTE
smote = SMOTE(random_state=42)
X_resampled, y_resampled = smote.fit_resample(X, y)

# 4. Check class distribution after SMOTE
print("\nAfter SMOTE:")
print(Counter(y_resampled))

# 5. Plot class distribution
before = Counter(y)
after = Counter(y_resampled)

fig, axes = plt.subplots(1, 2, figsize=(9, 4))

axes[0].bar(before.keys(), before.values())
axes[0].set_title("Before SMOTE")
axes[0].set_xlabel("Class")
axes[0].set_ylabel("Count")

axes[1].bar(after.keys(), after.values())
axes[1].set_title("After SMOTE")
axes[1].set_xlabel("Class")
axes[1].set_ylabel("Count")

plt.tight_layout()
plt.show()