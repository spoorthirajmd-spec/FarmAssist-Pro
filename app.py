from dotenv import load_dotenv
load_dotenv()
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from google import genai
import os

app = Flask(__name__)
CORS(app)

# 1. PASTE YOUR NEW API KEY HERE
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=GEMINI_API_KEY)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data['message']
        
        # 2. This makes Gemini answer like a poultry expert for India
        prompt = f"You are FarmAssist Pro, a poultry expert for India. Answer in 3 short, simple points in English. Question: {user_message}"
        
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        
        return jsonify({"reply": response.text})
        
    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"})


if __name__ == '__main__':
    app.run(debug=True)