"""
Test script to verify all 8 models are available
"""
import os
from src.predict import load_model

models = [
    'GradientBoosting',
    'SVM',
    'KNN',
    'LogisticRegression',
    'AdaBoost',
    'RandomForest',
    'DecisionTree',
    'NaiveBayes'
]

print("="*50)
print("Testing All 8 Models")
print("="*50)

all_ok = True
for model_name in models:
    try:
        model = load_model(model_name)
        print(f"[OK] {model_name:20s} - Available")
    except Exception as e:
        print(f"[FAIL] {model_name:20s} - FAILED: {e}")
        all_ok = False

print("="*50)
if all_ok:
    print("[OK] All 8 models are available and working!")
else:
    print("[FAIL] Some models failed. Please train models first:")
    print("  python src/train_models.py")

