# Quick Start Guide

## Installation

1. **Create virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

2. **Activate virtual environment**
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the System

### Step 1: Train Models (Required First Time)

```bash
python src/train_models.py
```

This will:
- Train Decision Tree, Random Forest, and Naive Bayes models
- Save models to `models/` directory
- Generate accuracy comparison plots

**Expected time:** 1-2 minutes

### Step 2: Run GUI Application

```bash
python main.py
```

Or:

```bash
python src/gui.py
```

## Using the GUI

1. **Disease Prediction Tab:**
   - Select symptoms from the checklist
   - Enter your city name (e.g., "Dhaka", "Rajshahi", "Chittagong")
   - Choose a model (RandomForest, DecisionTree, or NaiveBayes)
   - Click "Predict Disease"
   - View results including predicted disease, advice, and nearby doctors

2. **Prediction History Tab:**
   - View all previous predictions
   - See timestamps and results

3. **Model Performance Tab:**
   - View model accuracy comparison
   - See confusion matrix

## Testing

Run the test script to verify everything works:

```bash
python test_system.py
```

## Troubleshooting

- **"Model not found" error**: Run `python src/train_models.py` first
- **Import errors**: Make sure all dependencies are installed: `pip install -r requirements.txt`
- **GUI not displaying**: Ensure tkinter is installed (usually comes with Python)

## Example Usage

1. Select symptoms: fever, cough, headache
2. Enter city: Dhaka
3. Select model: RandomForest
4. Click "Predict Disease"
5. View results with predicted disease, advice, and nearby doctors

## Important Notes

⚠️ **This system is for educational purposes only. It should NOT replace professional medical advice.**

