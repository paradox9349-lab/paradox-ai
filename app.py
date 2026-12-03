import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai

app = Flask(__name__)
# CORS allow karta hai taaki aapki website (HTML) is server se baat kar sake
CORS(app) 

# API Key Render ke Environment Variables se aayegi
API_KEY = os.environ.get("GEMINI_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel('gemini-1.5-flash')
else:
    model = None
    print("WARNING: GEMINI_API_KEY not found!")

@app.route('/', methods=['GET'])
def home():
    return "Paradox AI Server is running!"

@app.route('/chat', methods=['POST'])
def chat():
    if not model:
        return jsonify({'reply': 'Server par API key set nahi hai. Please check Render settings.'}), 500

    data = request.get_json()
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({'error': 'Message required'}), 400
    
    try:
        # AI se jawab mangwao
        response = model.generate_content(user_message)
        return jsonify({'reply': response.text})
    except Exception as e:
        return jsonify({'reply': 'Error: ' + str(e)}), 500

if __name__ == '__main__':
    # Render automatically PORT set karta hai
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
