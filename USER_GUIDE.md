# User Guide: How to Input Symptoms and Get Disease Predictions

## Quick Start

### Step 1: Launch the Application

1. Open your terminal/command prompt
2. Navigate to the project directory
3. Run the application:
   ```bash
   python main.py
   ```
   Or:
   ```bash
   python src/gui.py
   ```

### Step 2: Input Your Symptoms

The GUI will open with the **"Disease Prediction"** tab. Here's how to input your symptoms:

#### Method 1: Using Checkboxes (Recommended)

1. **Find your symptoms** in the left panel:
   - Scroll through the list of 132 symptoms
   - Use the **Search box** at the top to quickly find symptoms
   - Type keywords like "fever", "cough", "headache", etc.

2. **Select symptoms** by checking the boxes:
   - Click the checkbox next to each symptom you're experiencing
   - Selected symptoms will be marked with a checkmark
   - You can select multiple symptoms

3. **Common symptoms to look for:**
   - **Fever**: High Fever, Mild Fever
   - **Cough**: Cough
   - **Headache**: Headache
   - **Stomach**: Stomach Pain, Abdominal Pain
   - **Skin**: Skin Rash, Itching
   - **Breathing**: Breathlessness, Chest Pain
   - **Fatigue**: Fatigue, Lethargy
   - And many more...

#### Method 2: Using Search Feature

1. **Type in the search box** at the top of the symptoms list
2. **Filter symptoms** by typing keywords:
   - Example: Type "fever" to see all fever-related symptoms
   - Example: Type "pain" to see all pain-related symptoms
   - Example: Type "skin" to see all skin-related symptoms
3. **Clear the search** by clicking the "Clear" button or deleting the text

### Step 3: Enter Your City

1. In the **"Enter City"** field on the right side, type your city name
2. **Example cities** available in the system:
   - Dhaka
   - Rajshahi
   - Chittagong
   - Sylhet
   - (You can enter any city, but doctors are available for the cities above)

### Step 4: Select a Model (Optional)

1. Choose a machine learning model from the dropdown:
   - **RandomForest** (Recommended - Default)
   - **DecisionTree**
   - **NaiveBayes**

### Step 5: Get Prediction

1. Click the **"Predict Disease"** button
2. Wait a few seconds for the system to process
3. View your results in the results panel

## Understanding the Results

After clicking "Predict Disease", you'll see:

### 1. Predicted Disease
- The disease that matches your symptoms
- **Confidence Score**: How confident the model is (as a percentage)
- **Model Used**: Which ML model made the prediction

### 2. Recommendations
- **Medical Advice**: Specific advice for the predicted disease
- **Recommended Specialist**: Type of doctor you should consult
  - Examples: Cardiologist, Neurologist, General Physician, etc.

### 3. Nearby Doctors
- List of doctors in your city matching the recommended specialty
- Information includes:
  - Doctor's name
  - Specialty
  - Hospital name
  - Phone number
  - City

## Example Usage

### Example 1: Common Cold Symptoms

1. **Select symptoms:**
   - ✓ Cough
   - ✓ Continuous Sneezing
   - ✓ Chills
   - ✓ Runny Nose

2. **Enter city:** Dhaka

3. **Click "Predict Disease"**

4. **Result:** 
   - Predicted Disease: Common Cold
   - Advice: Rest adequately, stay hydrated...
   - Recommended Specialist: General Physician
   - Nearby Doctors: List of general physicians in Dhaka

### Example 2: Stomach Issues

1. **Select symptoms:**
   - ✓ Stomach Pain
   - ✓ Acidity
   - ✓ Vomiting
   - ✓ Indigestion

2. **Enter city:** Rajshahi

3. **Click "Predict Disease"**

4. **Result:**
   - Predicted Disease: Peptic Ulcer Disease or GERD
   - Advice: Avoid spicy foods and alcohol...
   - Recommended Specialist: Gastroenterologist
   - Nearby Doctors: List of gastroenterologists in Rajshahi

### Example 3: Skin Problems

1. **Select symptoms:**
   - ✓ Itching
   - ✓ Skin Rash
   - ✓ Nodal Skin Eruptions

2. **Enter city:** Chittagong

3. **Click "Predict Disease"**

4. **Result:**
   - Predicted Disease: Fungal Infection or Allergy
   - Advice: Keep affected area clean...
   - Recommended Specialist: Dermatologist
   - Nearby Doctors: List of dermatologists in Chittagong

## Tips for Best Results

1. **Select multiple symptoms**: The more symptoms you select, the more accurate the prediction
2. **Be specific**: Select all relevant symptoms you're experiencing
3. **Use search**: If you can't find a symptom, use the search box
4. **Check history**: View your previous predictions in the "Prediction History" tab
5. **Try different models**: If you're not satisfied, try a different ML model

## Viewing Prediction History

1. Click on the **"Prediction History"** tab
2. View all your previous predictions with:
   - Date and time
   - Predicted disease
   - Confidence score
   - Symptoms selected
   - Recommended specialist
3. **Clear history** by clicking the "Clear History" button

## Viewing Model Performance

1. Click on the **"Model Performance"** tab
2. View:
   - Accuracy comparison chart for all models
   - Confusion matrix for the best performing model

## Troubleshooting

### Problem: "Please select at least one symptom"
- **Solution**: Make sure you've checked at least one symptom checkbox

### Problem: "Please enter a city name"
- **Solution**: Type your city name in the city field

### Problem: "Model not found" error
- **Solution**: Run `python src/train_models.py` first to train the models

### Problem: Can't find a specific symptom
- **Solution**: Use the search box to filter symptoms by keywords

### Problem: No doctors found
- **Solution**: Try a different city or consult a General Physician

## Important Notes

⚠️ **Medical Disclaimer**: 
- This system is for **educational purposes only**
- It should **NOT replace professional medical advice**
- Always consult a qualified healthcare professional for proper diagnosis and treatment
- The predictions are based on machine learning models and may not be 100% accurate

## Need Help?

1. Check the **README.md** file for technical details
2. Review the **QUICK_START.md** for installation instructions
3. Run `python test_system.py` to verify everything is working

---

**Happy Predicting! Stay Healthy!** 🏥

