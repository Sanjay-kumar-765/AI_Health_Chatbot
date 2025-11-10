HEALTH_DATABASE = {
    'headache|migraine': """**Headache/Migraine Relief:**
• Drink water immediately
• Rest in dark, quiet room
• Cold/warm compress
• OTC pain relievers
• Avoid triggers (stress, certain foods)
⚠️ See doctor if sudden, severe, or with fever/stiff neck.""",

    'fever|temperature': """**Fever Management:**
• Rest and hydrate
• Acetaminophen/ibuprofen
• Cool compress
• Light clothing
• Monitor temperature
⚠️ Doctor if >103°F or lasts >3 days.""",

    'cold|flu|cough|runny nose': """**Cold/Flu Care:**
• Rest 7-9 hours
• Warm fluids (tea, soup)
• Humidifier
• Salt water gargle
• OTC medications
⚠️ Doctor if symptoms worsen after 7 days.""",

    'covid|coronavirus': """**COVID-19 Guidance:**
• Isolate immediately
• Rest and hydrate
• Monitor symptoms
• Pulse oximeter for O2 levels
• Get tested
⚠️ Seek emergency care if difficulty breathing, chest pain, confusion.""",

    'asthma|breathing|wheezing': """**Asthma Management:**
• Use prescribed inhaler
• Avoid triggers (smoke, allergens)
• Monitor peak flow
• Keep rescue inhaler handy
• Regular check-ups
⚠️ Emergency if severe breathing difficulty.""",

    'diabetes|blood sugar|insulin': """**Diabetes Care:**
• Monitor blood sugar regularly
• Take medications as prescribed
• Low glycemic diet
• Regular exercise
• Foot care daily
• A1C test every 3 months
⚠️ Emergency if very high/low blood sugar.""",

    'hypertension|blood pressure|bp': """**Blood Pressure Control:**
• DASH diet (low sodium)
• Regular exercise
• Maintain healthy weight
• Limit alcohol
• Manage stress
• Take medications as prescribed
⚠️ Monitor regularly, target <130/80.""",

    'heart|cardiac|chest pain': """**Heart Health:**
• Low-fat, low-sodium diet
• Regular exercise (doctor approved)
• Quit smoking
• Manage stress
• Take prescribed medications
⚠️ EMERGENCY: Call 911 for chest pain, shortness of breath.""",

    'stroke|paralysis': """**Stroke Warning - FAST:**
• Face drooping
• Arm weakness
• Speech difficulty
• Time to call 911
⚠️ EMERGENCY: Immediate medical attention critical.""",

    'arthritis|joint pain': """**Arthritis Management:**
• Regular gentle exercise
• Hot/cold therapy
• Maintain healthy weight
• Anti-inflammatory medications
• Physical therapy
• Joint protection techniques
⚠️ See rheumatologist for persistent pain.""",

    'back pain|spine': """**Back Pain Relief:**
• Rest but stay active
• Ice first 48 hours, then heat
• Gentle stretching
• Good posture
• Ergonomic workspace
• OTC pain relievers
⚠️ Doctor if severe, radiating pain, or numbness.""",

    'kidney|renal': """**Kidney Health:**
• Drink plenty of water
• Low sodium diet
• Control blood pressure/diabetes
• Avoid NSAIDs overuse
• Regular check-ups
⚠️ Doctor if blood in urine, severe pain.""",

    'liver|hepatitis': """**Liver Health:**
• Limit alcohol
• Healthy weight
• Avoid toxins
• Vaccinations (Hep A/B)
• Regular screening
• Balanced diet
⚠️ Doctor if jaundice, severe fatigue.""",

    'thyroid|hypothyroid|hyperthyroid': """**Thyroid Management:**
• Take medications as prescribed
• Regular blood tests
• Iodine-rich foods (if deficient)
• Manage stress
• Regular check-ups
⚠️ Monitor symptoms, adjust meds with doctor.""",

    'anemia|iron|fatigue': """**Anemia Treatment:**
• Iron-rich foods (red meat, spinach, beans)
• Vitamin C with iron
• Iron supplements if prescribed
• Treat underlying cause
• Regular blood tests
⚠️ Doctor if severe fatigue, pale skin.""",

    'allergy|allergic|hay fever': """**Allergy Management:**
• Identify and avoid triggers
• Antihistamines
• Keep windows closed during high pollen
• Air purifiers
• Shower after outdoor activities
⚠️ Emergency if difficulty breathing (anaphylaxis).""",

    'skin|rash|eczema|psoriasis': """**Skin Condition Care:**
• Moisturize regularly
• Avoid irritants
• Gentle, fragrance-free products
• Prescribed creams/ointments
• Avoid scratching
• Manage stress
⚠️ Doctor if severe, spreading, or infected.""",

    'acne|pimple': """**Acne Treatment:**
• Gentle cleanser twice daily
• Avoid touching face
• Non-comedogenic products
• Benzoyl peroxide or salicylic acid
• Change pillowcases regularly
⚠️ Dermatologist if severe or scarring.""",

    'depression|sad|depressed': """**Depression Support:**
• Talk to mental health professional
• Regular exercise
• Adequate sleep
• Social connections
• Healthy diet
• Medication if prescribed
⚠️ EMERGENCY: Call 988 for suicidal thoughts.""",

    'anxiety|panic|worried': """**Anxiety Management:**
• Deep breathing (4-7-8 technique)
• Regular exercise
• Limit caffeine
• Adequate sleep
• Therapy/counseling
• Meditation/mindfulness
⚠️ Seek help if interfering with daily life.""",

    'insomnia|sleep|cant sleep': """**Sleep Improvement:**
• Consistent schedule
• 7-9 hours nightly
• Dark, cool room (60-67°F)
• No screens 1 hour before bed
• No caffeine after 2 PM
• Relaxing routine
⚠️ Doctor if chronic insomnia.""",

    'obesity|overweight|weight loss': """**Weight Management:**
• Calorie deficit (500-750/day)
• Whole, unprocessed foods
• Regular exercise (250+ min/week)
• Track food intake
• Adequate sleep
• Manage stress
⚠️ Consult healthcare provider for plan.""",

    'malnutrition|underweight': """**Healthy Weight Gain:**
• Calorie surplus
• Frequent small meals
• Nutrient-dense foods
• Protein with each meal
• Strength training
• Smoothies/shakes
⚠️ Doctor if unintentional weight loss.""",

    'dehydration|thirsty': """**Hydration:**
• Drink 8+ glasses water daily
• More if exercising/hot weather
• Electrolyte drinks if severe
• Eat water-rich foods
• Monitor urine color (pale yellow)
⚠️ Emergency if severe dizziness, confusion.""",

    'diarrhea|loose stool': """**Diarrhea Treatment:**
• Stay hydrated (water, broth)
• BRAT diet (bananas, rice, applesauce, toast)
• Avoid dairy, fatty foods
• Probiotics
• OTC anti-diarrheal if needed
⚠️ Doctor if bloody, severe, or lasts >2 days.""",

    'constipation|cant poop': """**Constipation Relief:**
• Increase fiber (fruits, vegetables, whole grains)
• Drink more water
• Regular exercise
• Don't ignore urge
• Prune juice
• Stool softener if needed
⚠️ Doctor if severe pain or blood.""",

    'nausea|vomiting|throw up': """**Nausea Relief:**
• Sip clear fluids slowly
• Ginger tea or ginger ale
• BRAT diet when tolerated
• Avoid strong smells
• Rest
• Small, frequent meals
⚠️ Doctor if persistent, bloody, or severe dehydration.""",

    'stomach|gastritis|ulcer': """**Stomach Issues:**
• Avoid spicy, acidic foods
• Small, frequent meals
• Avoid NSAIDs
• Reduce stress
• Antacids if needed
• Avoid alcohol/smoking
⚠️ Doctor if severe pain, black stools, vomiting blood.""",

    'gerd|acid reflux|heartburn': """**GERD Management:**
• Avoid trigger foods (spicy, fatty, acidic)
• Eat smaller meals
• Don't lie down after eating
• Elevate head of bed
• Lose excess weight
• Antacids/PPIs as prescribed
⚠️ Doctor if frequent or severe.""",

    'uti|urinary|bladder infection': """**UTI Treatment:**
• Drink lots of water
• Urinate frequently
• Cranberry juice
• Antibiotics as prescribed
• Avoid irritants (caffeine, alcohol)
• Wipe front to back
⚠️ Doctor immediately for treatment.""",

    'pneumonia|lung infection': """**Pneumonia Care:**
• Take antibiotics as prescribed
• Rest completely
• Stay hydrated
• Use humidifier
• Deep breathing exercises
• Follow-up X-ray
⚠️ Emergency if difficulty breathing, chest pain.""",

    'bronchitis|chest congestion': """**Bronchitis Treatment:**
• Rest and fluids
• Humidifier
• Avoid smoke/irritants
• Cough suppressant at night
• Expectorant during day
• Honey for cough
⚠️ Doctor if high fever or lasts >3 weeks.""",

    'sinusitis|sinus infection': """**Sinus Infection Relief:**
• Saline nasal rinse
• Steam inhalation
• Warm compress on face
• Stay hydrated
• Decongestants
• Sleep with head elevated
⚠️ Doctor if severe or lasts >10 days.""",

    'ear infection|earache': """**Ear Infection Care:**
• Warm compress on ear
• OTC pain relievers
• Keep ear dry
• Don't insert objects in ear
• Antibiotics if prescribed
⚠️ Doctor if severe pain, fever, or drainage.""",

    'pink eye|conjunctivitis': """**Pink Eye Treatment:**
• Warm/cool compress
• Artificial tears
• Avoid touching eyes
• Wash hands frequently
• Don't share towels
• Antibiotic drops if bacterial
⚠️ Doctor if vision changes or severe.""",

    'dental|tooth|cavity|gum': """**Dental Health:**
• Brush twice daily (2 minutes)
• Floss daily
• Regular dental check-ups
• Limit sugar
• Fluoride toothpaste
• Don't smoke
⚠️ Dentist for pain, bleeding gums, cavities.""",

    'osteoporosis|bone': """**Bone Health:**
• Calcium-rich foods (dairy, leafy greens)
• Vitamin D (sunlight, supplements)
• Weight-bearing exercise
• Avoid smoking/excess alcohol
• Bone density test
• Fall prevention
⚠️ Doctor for fractures or bone pain.""",

    'cancer|tumor|oncology': """**Cancer Support:**
• Follow oncologist's treatment plan
• Nutrition support
• Manage side effects
• Support groups
• Mental health care
• Regular monitoring
⚠️ Immediate care for severe symptoms.""",

    'alzheimer|dementia|memory': """**Memory Support:**
• Mental stimulation
• Social engagement
• Regular exercise
• Healthy diet (Mediterranean)
• Manage cardiovascular risk
• Medications as prescribed
⚠️ Doctor for progressive memory loss.""",

    'parkinson|tremor': """**Parkinson's Management:**
• Take medications on schedule
• Physical therapy
• Occupational therapy
• Regular exercise
• Balanced diet
• Support groups
⚠️ Neurologist for symptom management.""",

    'epilepsy|seizure': """**Seizure Management:**
• Take anti-seizure meds consistently
• Adequate sleep
• Avoid triggers
• Medical alert bracelet
• Seizure action plan
• Regular monitoring
⚠️ EMERGENCY: Call 911 if seizure >5 minutes.""",

    'multiple sclerosis|ms': """**MS Management:**
• Disease-modifying therapy
• Physical therapy
• Manage fatigue
• Stay cool
• Balanced diet
• Stress management
⚠️ Neurologist for relapses.""",

    'pregnancy|pregnant': """**Pregnancy Care:**
• Prenatal vitamins (folic acid)
• Regular OB appointments
• Healthy diet
• Moderate exercise
• Avoid alcohol/smoking
• Adequate rest
⚠️ OB for any concerns, bleeding, severe pain.""",

    'menstrual|period|cramps': """**Menstrual Relief:**
• Heat pad on abdomen
• OTC pain relievers
• Light exercise
• Adequate hydration
• Reduce caffeine
• Track cycle
⚠️ Doctor if very heavy, severe pain, or irregular.""",

    'menopause|hot flash': """**Menopause Management:**
• Dress in layers
• Stay cool
• Regular exercise
• Healthy diet
• Adequate calcium/vitamin D
• Hormone therapy if appropriate
⚠️ Doctor for severe symptoms.""",

    'std|sexually transmitted': """**STD Prevention/Care:**
• Use protection
• Regular testing
• Limit partners
• Get vaccinated (HPV, Hep B)
• Complete treatment if diagnosed
• Notify partners
⚠️ Doctor for testing and treatment.""",

    'hiv|aids': """**HIV Management:**
• Antiretroviral therapy (ART) daily
• Regular viral load monitoring
• Prevent opportunistic infections
• Healthy lifestyle
• Mental health support
• Safe practices
⚠️ Infectious disease specialist care.""",

    'tuberculosis|tb': """**TB Treatment:**
• Complete full antibiotic course (6-9 months)
• Isolate during infectious period
• Wear mask
• Good ventilation
• Nutritious diet
• Regular monitoring
⚠️ Public health follow-up essential.""",

    'malaria|mosquito': """**Malaria Treatment:**
• Antimalarial medications as prescribed
• Rest and hydration
• Fever management
• Prevent mosquito bites
• Bed nets
• Repellent
⚠️ Emergency if severe symptoms.""",

    'dengue|dengue fever': """**Dengue Care:**
• Rest and hydration
• Acetaminophen for fever (NOT aspirin)
• Monitor for warning signs
• Platelet count monitoring
• Prevent mosquito bites
⚠️ Emergency if severe abdominal pain, bleeding.""",

    'chickenpox|varicella': """**Chickenpox Care:**
• Calamine lotion for itching
• Oatmeal baths
• Trim nails (prevent scratching)
• Acetaminophen for fever
• Stay home (contagious)
• Hydrate
⚠️ Doctor if high fever, difficulty breathing.""",

    'measles|rubeola': """**Measles Care:**
• Rest and isolation
• Fever management
• Hydration
• Vitamin A supplementation
• Dim lights (photophobia)
• Vaccination prevention
⚠️ Doctor immediately, highly contagious.""",

    'mumps': """**Mumps Care:**
• Rest and isolation
• Soft foods
• Cold/warm compress on swollen glands
• Pain relievers
• Hydration
• Vaccination prevention
⚠️ Doctor for complications.""",

    'whooping cough|pertussis': """**Whooping Cough:**
• Antibiotics as prescribed
• Rest and hydration
• Humidifier
• Small, frequent meals
• Avoid irritants
• Isolation
⚠️ Emergency if difficulty breathing, especially infants."""
}

def get_health_info(message):
    """Search health database for relevant information"""
    message_lower = message.lower()
    
    # Greetings
    if any(word in message_lower for word in ['hello', 'hi', 'hey', 'hii']):
        return """Hello! 👋 I'm your AI Health Assistant.

I can provide information about 50+ health conditions including:
• Common symptoms (headache, fever, cold, flu)
• Chronic diseases (diabetes, hypertension, asthma)
• Mental health (depression, anxiety)
• Digestive issues (GERD, constipation, diarrhea)
• Infections (UTI, pneumonia, COVID)
• And many more!

What health topic would you like to know about?

⚠️ Always consult healthcare professionals for medical advice."""

    # Thanks
    if any(word in message_lower for word in ['thank', 'thanks']):
        return "You're welcome! 😊 Feel free to ask more health questions. Stay healthy! 💚"
    
    # Search database
    for keywords, response in HEALTH_DATABASE.items():
        if any(keyword in message_lower for keyword in keywords.split('|')):
            return response
    
    # Default
    return """I can provide information about many health conditions:

**Common:** Headache, Fever, Cold, Flu, COVID-19
**Chronic:** Diabetes, Hypertension, Asthma, Arthritis
**Heart:** Cardiac issues, Stroke prevention
**Digestive:** GERD, Constipation, Diarrhea, Ulcers
**Mental:** Depression, Anxiety, Insomnia
**Infections:** UTI, Pneumonia, Bronchitis, Sinusitis
**Skin:** Acne, Eczema, Psoriasis
**And 30+ more conditions!

Please ask about a specific condition or symptom.

⚠️ For emergencies, call emergency services immediately."""
