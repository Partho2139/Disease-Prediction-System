"""
Script to expand doctors.csv with more doctors and information
"""
import pandas as pd
import random

# Read existing doctors
try:
    df = pd.read_csv('data/doctors.csv')
except:
    df = pd.DataFrame(columns=['name', 'specialty', 'city', 'phone', 'hospital'])

# Additional specialties
specialties = [
    'Cardiologist', 'Neurologist', 'Gastroenterologist', 'Dermatologist', 'Endocrinologist',
    'Pulmonologist', 'Hepatologist', 'Infectious Disease Specialist', 'Orthopedist', 'Allergist',
    'Proctologist', 'Vascular Surgeon', 'Rheumatologist', 'Urologist', 'ENT Specialist',
    'General Physician', 'Ophthalmologist', 'General Surgeon', 'Hematologist', 'Nephrologist',
    'Gynecologist', 'Oncologist', 'Psychiatrist', 'Pediatrician', 'Anesthesiologist',
    'Radiologist', 'Pathologist', 'Emergency Medicine Specialist', 'Intensivist', 'Nephrologist'
]

cities = ['Dhaka', 'Rajshahi', 'Chittagong', 'Sylhet', 'Khulna', 'Barisal', 'Rangpur', 'Mymensingh']

hospitals = [
    'Square Hospital', 'Apollo Hospital', 'United Hospital', 'Bangabandhu Sheikh Mujib Medical University',
    'Rajshahi Medical College', 'Chittagong Medical College', 'Sylhet Medical College', 'Khulna Medical College',
    'National Institute of Diseases', 'Ibrahim Cardiac Hospital', 'National Heart Foundation',
    'Labaid Specialized Hospital', 'Popular Diagnostic Centre', 'Evercare Hospital', 'Anwar Khan Modern Hospital',
    'Central Hospital', 'Ibn Sina Hospital', 'City Hospital', 'Medinova Medical Services',
    'Asgar Ali Hospital', 'Ad-din Hospital', 'Shahid Suhrawardy Hospital', 'Dhaka Medical College Hospital'
]

# Generate more doctors
new_doctors = []
first_names = ['Anik', 'Priya', 'Mohammad', 'Fatima', 'Rajesh', 'Sarah', 'Hasan', 'Nusrat', 'Kamal', 'Rina',
               'Imran', 'Laila', 'Tariq', 'Nasreen', 'Farid', 'Meera', 'Arif', 'Sharmin', 'Rashed', 'Tahmina',
               'Sohel', 'Fahmida', 'Ziaur', 'Nasima', 'Monir', 'Salma', 'Rafiqul', 'Nargis', 'Ashraf', 'Roksana',
               'Masud', 'Jahanara', 'Khaled', 'Rehana', 'Sirajul', 'Mahbub', 'Farida', 'Azizur', 'Rokeya', 'Abdul',
               'Shahnaz', 'Habibur', 'Momena', 'Shahidul', 'Ayesha', 'Rashid', 'Nazrul', 'Shamsul', 'Karim', 'Jamil',
               'Rafiq', 'Nurul', 'Shahid', 'Mamun', 'Rifat', 'Tareq', 'Nazim', 'Shafiq', 'Rashidul', 'Nazmul']

last_names = ['Rahman', 'Das', 'Ali', 'Khan', 'Kumar', 'Ahmed', 'Mahmud', 'Jahan', 'Hossain', 'Begum',
              'Hasan', 'Islam', 'Chowdhury', 'Akter', 'Karim', 'Banu', 'Rana', 'Khatun', 'Alam', 'Parvin',
              'Chowdhury', 'Miah', 'Uddin', 'Molla', 'Sarkar', 'Mondal', 'Roy', 'Dutta', 'Biswas', 'Ghosh',
              'Saha', 'Mandal', 'Pal', 'Deb', 'Sen', 'Bose', 'Mitra', 'Ganguly', 'Mukherjee', 'Chatterjee']

for i in range(200):  # Add 200 more doctors
    first = random.choice(first_names)
    last = random.choice(last_names)
    name = f"Dr. {first} {last}"
    specialty = random.choice(specialties)
    city = random.choice(cities)
    phone = f"01{random.randint(1,9)}{random.randint(10000000, 99999999)}"
    hospital = random.choice(hospitals)
    
    new_doctors.append({
        'name': name,
        'specialty': specialty,
        'city': city,
        'phone': phone,
        'hospital': hospital
    })

# Create DataFrame
new_df = pd.DataFrame(new_doctors)

# Combine with existing
if not df.empty:
    combined_df = pd.concat([df, new_df], ignore_index=True)
else:
    combined_df = new_df

# Remove duplicates
combined_df = combined_df.drop_duplicates(subset=['name', 'city', 'specialty'])

# Save
combined_df.to_csv('data/doctors.csv', index=False)
print(f"Total doctors: {len(combined_df)}")
print(f"Specialties: {combined_df['specialty'].nunique()}")
print(f"Cities: {combined_df['city'].nunique()}")
print("Doctors database expanded successfully!")

