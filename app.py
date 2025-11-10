from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
import requests

load_dotenv()

app = Flask(__name__)

GROQ_API_KEY = os.getenv('GROQ_API_KEY', '')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_message = request.json.get('message')
        
        if not user_message:
            return jsonify({
                'response': 'Please enter a message.',
                'status': 'error'
            }), 400
        
        if GROQ_API_KEY:
            url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            }
            data = {
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": "You are a helpful health assistant. Provide accurate, empathetic health information. Always remind users to consult healthcare professionals for medical advice."},
                    {"role": "user", "content": user_message}
                ],
                "temperature": 0.7,
                "max_tokens": 500
            }
            
            response = requests.post(url, headers=headers, json=data, timeout=30)
            
            if response.status_code == 200:
                bot_response = response.json()['choices'][0]['message']['content']
            else:
                bot_response = "API error. Please check your GROQ_API_KEY."
        else:
            bot_response = "Please set GROQ_API_KEY in .env file. Get free API key from https://console.groq.com/keys"
        
        return jsonify({
            'response': bot_response,
            'status': 'success'
        })
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({
            'response': 'Sorry, something went wrong. Please try again.',
            'status': 'error'
        }), 500

if __name__ == '__main__':
    print("AI Health Chatbot")
    print("Open http://localhost:5000")
    if GROQ_API_KEY:
        print("Powered by Groq AI")
    else:
        print("Set GROQ_API_KEY in .env file")
        print("Get free key: https://console.groq.com/keys")
    app.run(debug=True, port=5000)
