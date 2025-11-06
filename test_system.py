"""
Quick test script to verify the system works
"""
import os
import sys

# Add src directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all modules can be imported"""
    print("Testing imports...")
    try:
        from src.predict import predict, get_recommendations
        from src.doctor_finder import find_doctor
        from src.rules_engine import run_rules
        from src.history import save_history, load_history
        print("[OK] All imports successful")
        return True
    except Exception as e:
        print(f"[ERROR] Import error: {e}")
        return False

def test_models():
    """Test if models exist"""
    print("\nTesting models...")
    model_files = [
        'models/randomforest_model.pkl',
        'models/decisiontree_model.pkl',
        'models/naivebayes_model.pkl',
        'models/label_encoder.pkl',
        'models/columns.pkl'
    ]
    
    all_exist = True
    for file in model_files:
        if os.path.exists(file):
            print(f"[OK] {file} exists")
        else:
            print(f"[ERROR] {file} missing")
            all_exist = False
    
    return all_exist

def test_data():
    """Test if data files exist"""
    print("\nTesting data files...")
    data_files = [
        'data/Training.csv',
        'data/Testing.csv',
        'data/rules.json',
        'data/doctors.csv'
    ]
    
    all_exist = True
    for file in data_files:
        if os.path.exists(file):
            print(f"[OK] {file} exists")
        else:
            print(f"[ERROR] {file} missing")
            all_exist = False
    
    return all_exist

def test_prediction():
    """Test prediction functionality"""
    print("\nTesting prediction...")
    try:
        from src.predict import predict
        
        # Create sample symptoms
        symptoms = {
            'fever': 1,
            'cough': 1,
            'headache': 1,
            'fatigue': 0
        }
        
        # Make prediction
        disease, rules, confidence = predict(symptoms, 'RandomForest')
        
        if disease:
            print(f"[OK] Prediction successful: {disease} (confidence: {confidence:.2%})")
            return True
        else:
            print("[ERROR] Prediction failed")
            return False
    except Exception as e:
        print(f"[ERROR] Prediction error: {e}")
        return False

def main():
    """Run all tests"""
    print("="*50)
    print("System Test")
    print("="*50)
    
    results = []
    results.append(("Imports", test_imports()))
    results.append(("Models", test_models()))
    results.append(("Data Files", test_data()))
    results.append(("Prediction", test_prediction()))
    
    print("\n" + "="*50)
    print("Test Summary")
    print("="*50)
    
    all_passed = True
    for name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{name}: {status}")
        if not result:
            all_passed = False
    
    print("="*50)
    
    if all_passed:
        print("[OK] All tests passed! System is ready to use.")
    else:
        print("[ERROR] Some tests failed. Please check the errors above.")
    
    return all_passed

if __name__ == "__main__":
    main()

