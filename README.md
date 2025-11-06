# AI-Powered Symptom-Based Disease Prediction and Recommendation System

A comprehensive machine learning-based system that predicts diseases from symptoms and provides recommendations including medical advice and nearby doctors.

## Features

- **Multiple ML Models**: Decision Tree, Random Forest, and Naive Bayes classifiers
- **Rule-Based Engine**: Knowledge base with disease-specific recommendations
- **Doctor Finder**: Find nearby doctors based on city and specialty
- **User-Friendly GUI**: Tkinter-based graphical interface
- **Prediction History**: Track all predictions with timestamps
- **Model Performance Visualization**: Compare model accuracies with charts
- **Comprehensive Dataset**: 132 symptoms and 40+ diseases

## Project Structure

```
project_root/
│
├── data/
│   ├── Training.csv          # Training dataset (3000 samples)
│   ├── Testing.csv           # Testing dataset (600 samples)
│   ├── rules.json            # Knowledge base with disease rules
│   ├── doctors.csv           # Doctor database
│   └── history.json          # User prediction history (auto-generated)
│
├── models/
│   ├── rf_model.pkl          # Random Forest model (auto-generated)
│   ├── dt_model.pkl          # Decision Tree model (auto-generated)
│   ├── nb_model.pkl          # Naive Bayes model (auto-generated)
│   ├── label_encoder.pkl     # Label encoder (auto-generated)
│   └── columns.pkl           # Feature columns (auto-generated)
│
├── src/
│   ├── __init__.py
│   ├── train_models.py       # Model training script
│   ├── predict.py            # Prediction pipeline
│   ├── rules_engine.py       # Rule-based engine
│   ├── doctor_finder.py      # Doctor finder module
│   ├── history.py            # History management
│   └── gui.py                # Main GUI application
│
├── results/
│   ├── accuracy_comparison.png    # Model accuracy chart (auto-generated)
│   └── confusion_matrix.png       # Confusion matrix (auto-generated)
│
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone or download the project**

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **Linux/Mac:**
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Step 1: Train the Models

Before using the prediction system, you need to train the machine learning models:

```bash
python src/train_models.py
```

This will:
- Load and preprocess the training data
- Train Decision Tree, Random Forest, and Naive Bayes models
- Evaluate model performance
- Save models to the `models/` directory
- Generate accuracy comparison and confusion matrix plots

**Expected Output:**
- Training accuracy: ~95-100%
- Models saved in `models/` directory
- Visualization plots in `results/` directory

### Step 2: Run the GUI Application

After training the models, launch the GUI:

```bash
python src/gui.py
```

Or use the main entry point:

```bash
python main.py
```

### Using the GUI

1. **Disease Prediction Tab:**
   - Select symptoms from the checklist
   - Enter your city name
   - Choose a model (RandomForest, DecisionTree, or NaiveBayes)
   - Click "Predict Disease"
   - View results including:
     - Predicted disease
     - Confidence score
     - Medical advice
     - Recommended specialist
     - Nearby doctors

2. **Prediction History Tab:**
   - View all previous predictions
   - See timestamps, symptoms, and results
   - Clear history if needed

3. **Model Performance Tab:**
   - View model accuracy comparison
   - See confusion matrix for the best model

## Technical Details

### Machine Learning Models

- **Decision Tree**: Fast, interpretable, good for categorical data
- **Random Forest**: Ensemble method, high accuracy, robust
- **Naive Bayes**: Probabilistic, fast, good baseline

### Dataset

- **132 Symptoms**: Comprehensive symptom list
- **40+ Diseases**: Various disease categories
- **Training Set**: 3000 samples
- **Testing Set**: 600 samples

### Features

- **Data Preprocessing**: Handles missing values, duplicates
- **Label Encoding**: Converts disease names to numeric labels
- **Stratified Splitting**: Maintains class distribution
- **Model Persistence**: Saves models using joblib
- **Rule Engine**: Knowledge-based recommendations
- **Doctor Database**: 50+ doctors across multiple cities

## File Descriptions

### Core Modules

- **train_models.py**: Trains all ML models and evaluates performance
- **predict.py**: Unified prediction pipeline combining ML and rules
- **rules_engine.py**: Rule-based checking for disease recommendations
- **doctor_finder.py**: Finds doctors by city and specialty
- **history.py**: Manages prediction history storage
- **gui.py**: Main graphical user interface

### Data Files

- **Training.csv**: Training dataset with symptoms and diseases
- **Testing.csv**: Testing dataset for model evaluation
- **rules.json**: Knowledge base with disease rules and advice
- **doctors.csv**: Doctor database with contact information

## Troubleshooting

### Common Issues

1. **"Model not found" error**
   - Solution: Run `python src/train_models.py` first

2. **"No symptoms loaded" error**
   - Solution: Ensure Training.csv exists in data/ directory

3. **Import errors**
   - Solution: Make sure all dependencies are installed: `pip install -r requirements.txt`

4. **GUI not displaying properly**
   - Solution: Ensure tkinter is installed (usually comes with Python)

## Dependencies

- pandas: Data manipulation
- numpy: Numerical computing
- scikit-learn: Machine learning
- joblib: Model persistence
- matplotlib: Plotting
- seaborn: Statistical visualization
- tkinter: GUI framework (usually pre-installed)

## Future Enhancements

- Web-based interface using Flask
- API endpoints for integration
- Real-time doctor availability
- Multi-language support
- Mobile app version
- Integration with health records

## Important Notes

⚠️ **Disclaimer**: This system is for educational purposes only. It should NOT replace professional medical advice, diagnosis, or treatment. Always consult qualified healthcare professionals for medical concerns.

## License

This project is open source and available for educational purposes.

## Author

AI-Powered Disease Prediction System
Developed for educational and research purposes

## Acknowledgments

- Dataset inspired by open-source disease prediction projects
- Scikit-learn community for ML tools
- Python community for excellent libraries

---

**For questions or issues, please check the troubleshooting section or review the code documentation.**

