import re
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import numpy as np

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Training data with intents
TRAINING_DATA = {
    'symptom_headache': [
        'I have a headache', 'my head hurts', 'headache pain', 'head is pounding',
        'migraine', 'severe headache', 'head pain', 'throbbing head'
    ],
    'symptom_fever': [
        'I have fever', 'high temperature', 'feeling hot', 'body temperature high',
        'fever symptoms', 'running a fever', 'feverish', 'burning up'
    ],
    'symptom_cold': [
        'I have a cold', 'runny nose', 'sneezing', 'stuffy nose', 'cold symptoms',
        'flu symptoms', 'cough and cold', 'sore throat', 'congestion'
    ],
    'mental_health': [
        'feeling stressed', 'anxiety', 'depressed', 'mental health', 'panic attack',
        'worried', 'anxious', 'stress management', 'feeling down', 'overwhelmed'
    ],
    'nutrition': [
        'healthy diet', 'what should I eat', 'nutrition advice', 'food recommendations',
        'balanced diet', 'vitamins', 'meal plan', 'healthy eating', 'diet tips'
    ],
    'exercise': [
        'exercise routine', 'workout plan', 'fitness tips', 'how to exercise',
        'physical activity', 'gym routine', 'cardio', 'strength training'
    ],
    'sleep': [
        'cant sleep', 'insomnia', 'sleep problems', 'trouble sleeping',
        'sleep better', 'sleep tips', 'restless nights', 'sleep quality'
    ],
    'chronic_diabetes': [
        'diabetes', 'blood sugar', 'insulin', 'diabetic', 'glucose levels',
        'type 2 diabetes', 'managing diabetes', 'diabetes care'
    ],
    'chronic_bp': [
        'blood pressure', 'hypertension', 'high bp', 'low bp', 'bp management',
        'blood pressure control', 'heart health'
    ],
    'weight': [
        'lose weight', 'weight loss', 'obesity', 'overweight', 'weight management',
        'diet for weight loss', 'how to lose weight', 'weight gain'
    ],
    'greeting': [
        'hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening',
        'greetings', 'whats up', 'howdy'
    ],
    'thanks': [
        'thank you', 'thanks', 'appreciate it', 'grateful', 'thanks a lot'
    ]
}

# Response templates for each intent
RESPONSES = {
    'symptom_headache': """**Headache Management:**
• Stay hydrated - drink plenty of water
• Rest in a quiet, dark room
• Apply cold/warm compress to forehead
• Take OTC pain relievers (acetaminophen/ibuprofen)
• Avoid bright lights and loud noises

⚠️ Seek medical attention if:
- Headache is sudden and severe
- Accompanied by fever, stiff neck, or confusion
- Lasts more than 3 days""",
    
    'symptom_fever': """**Fever Care:**
• Rest and stay hydrated
• Take fever-reducing medication (acetaminophen/ibuprofen)
• Use cool compresses
• Wear light clothing
• Monitor temperature regularly

⚠️ Consult a doctor if:
- Fever exceeds 103°F (39.4°C)
- Lasts more than 3 days
- Accompanied by severe symptoms""",
    
    'symptom_cold': """**Cold & Flu Relief:**
• Get plenty of rest
• Drink warm fluids (tea, soup, water)
• Use a humidifier
• Gargle with salt water for sore throat
• Take OTC cold medications as needed

⚠️ See a doctor if:
- Symptoms worsen after 7-10 days
- High fever or difficulty breathing
- Severe chest pain""",
    
    'mental_health': """**Stress & Anxiety Management:**
• Practice deep breathing exercises
• Regular physical exercise (30 min daily)
• Maintain consistent sleep schedule
• Talk to someone you trust
• Try meditation or yoga
• Limit caffeine and alcohol

⚠️ Seek professional help if:
- Symptoms interfere with daily life
- Experiencing panic attacks
- Thoughts of self-harm""",
    
    'nutrition': """**Healthy Eating Guidelines:**
• Eat 5+ servings of fruits/vegetables daily
• Choose whole grains over refined
• Include lean proteins (fish, chicken, beans)
• Healthy fats (nuts, avocado, olive oil)
• Limit processed foods and added sugars
• Stay hydrated (8 glasses water/day)

💡 Consult a nutritionist for personalized diet plans""",
    
    'exercise': """**Exercise Recommendations:**
• 150 min moderate aerobic activity/week
• OR 75 min vigorous activity/week
• Strength training 2x/week
• Include flexibility exercises
• Start slowly and increase gradually
• Warm up before, cool down after

💡 Consult a doctor before starting new exercise program""",
    
    'sleep': """**Better Sleep Tips:**
• Maintain consistent sleep schedule
• Create relaxing bedtime routine
• Keep bedroom cool, dark, and quiet
• Avoid screens 1 hour before bed
• Limit caffeine after 2 PM
• Exercise regularly (not before bed)
• Avoid large meals before sleep

⚠️ Consult a doctor if insomnia persists""",
    
    'chronic_diabetes': """**Diabetes Management:**
• Monitor blood sugar regularly
• Follow prescribed medication schedule
• Eat balanced meals (low glycemic index)
• Exercise regularly
• Maintain healthy weight
• Regular check-ups with healthcare team
• Foot care and eye exams

⚠️ Work closely with your endocrinologist""",
    
    'chronic_bp': """**Blood Pressure Management:**
• Reduce sodium intake (<2,300mg/day)
• DASH diet (fruits, vegetables, whole grains)
• Regular exercise (30 min most days)
• Maintain healthy weight
• Limit alcohol consumption
• Manage stress
• Take prescribed medications

⚠️ Monitor BP regularly and follow doctor's advice""",
    
    'weight': """**Weight Management:**
• Set realistic goals (1-2 lbs/week)
• Balanced diet with calorie control
• Regular physical activity
• Track food intake
• Get adequate sleep (7-9 hours)
• Manage stress
• Stay hydrated

💡 Consult healthcare provider for personalized plan""",
    
    'greeting': """Hello! 👋 I'm your AI Health Assistant powered by NLP and Machine Learning.

I can help you with:
• Symptom information (headache, fever, cold)
• Mental health support
• Nutrition and diet advice
• Exercise recommendations
• Sleep improvement tips
• Chronic condition management
• Weight management

What health topic would you like to discuss?

⚠️ Remember: This is general information. Always consult healthcare professionals for medical advice.""",
    
    'thanks': """You're welcome! 😊 

Feel free to ask any other health-related questions. Stay healthy and take care!

💡 Remember to consult healthcare professionals for personalized medical advice."""
}

class IntentClassifier:
    def __init__(self):
        self.pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(
                lowercase=True,
                stop_words='english',
                ngram_range=(1, 2),
                max_features=500
            )),
            ('classifier', MultinomialNB(alpha=0.1))
        ])
        self.intents = list(TRAINING_DATA.keys())
        
    def preprocess(self, text):
        # Convert to lowercase and remove special characters
        text = re.sub(r'[^a-zA-Z\s]', '', text.lower())
        return text
    
    def train(self, training_data):
        X_train = []
        y_train = []
        
        for intent, examples in training_data.items():
            for example in examples:
                X_train.append(self.preprocess(example))
                y_train.append(intent)
        
        self.pipeline.fit(X_train, y_train)
        print(f"✅ Model trained on {len(X_train)} examples across {len(self.intents)} intents")
        
    def predict(self, text):
        processed_text = self.preprocess(text)
        
        # Get prediction and probability
        intent = self.pipeline.predict([processed_text])[0]
        probabilities = self.pipeline.predict_proba([processed_text])[0]
        confidence = max(probabilities)
        
        # Get response
        response = RESPONSES.get(intent, RESPONSES['greeting'])
        
        return intent, confidence, response

def train_model():
    classifier = IntentClassifier()
    classifier.train(TRAINING_DATA)
    return classifier
