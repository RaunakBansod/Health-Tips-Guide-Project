


import os
import json
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Sample FAQs
FAQS = [
    {"question": "Is this site a substitute for medical advice?", "answer": "No. This site is for educational purposes only and does not provide medical advice, diagnosis, or treatment."},
    {"question": "How do I use the chatbot?", "answer": "Go to the Chatbot page, type your health-related question, and get instant answers powered by AI."},
    {"question": "Are the blog posts written by professionals?", "answer": "Our content is curated from reputable sources and reviewed for accuracy, but always consult a healthcare provider for personal advice."},
    {"question": "Is my data safe?", "answer": "We do not store your personal health data. See our Privacy Policy for more details."}
]
# Blog page route
@app.route('/blog')
def blog():
    with open(os.path.join('data', 'posts.json'), encoding='utf-8') as f:
        posts = json.load(f)
    return render_template('blog.html', posts=posts)

# Chatbot page route
@app.route('/chatbot')
def chatbot():
    return render_template('chatbot.html')

# Simple rule-based chatbot logic
def local_health_bot(message):
    msg = message.lower()
    if any(word in msg for word in ["nutrition", "diet", "food", "eat", "meal"]):
        return "A balanced diet rich in fruits, vegetables, whole grains, and lean proteins is key to good health."
    if any(word in msg for word in ["exercise", "workout", "fitness", "activity", "move", "gym"]):
        return "Regular physical activity, like brisk walking or cycling, helps maintain a healthy body and mind. Aim for at least 30 minutes most days."
    if any(word in msg for word in ["sleep", "insomnia", "rest"]):
        return "Adults should aim for 7-9 hours of quality sleep per night. Try to keep a consistent sleep schedule and limit screen time before bed."
    if any(word in msg for word in ["stress", "anxiety", "relax", "mental"]):
        return "Managing stress is important. Practice deep breathing, mindfulness, or take breaks to relax your mind."
    if any(word in msg for word in ["water", "hydrate", "drink"]):
        return "Staying hydrated is essential. Aim for 6-8 glasses of water a day, more if you are active or in hot weather."
    if any(word in msg for word in ["weight", "obese", "overweight"]):
        return "Maintaining a healthy weight reduces your risk of many diseases. Combine regular exercise with a balanced diet."
    if any(word in msg for word in ["heart", "cardio", "blood pressure"]):
        return "Heart health is vital. Eat less salt, exercise regularly, and manage stress for a healthy heart."
    if any(word in msg for word in ["immunity", "immune", "sick", "illness"]):
        return "Boost your immunity with a healthy diet, regular exercise, enough sleep, and good hygiene."
    # Add more rules as needed
    return "Sorry, I don’t have an answer for that, but here’s a general health tip: stay hydrated and get regular exercise."



@app.route('/')
def home():
    with open(os.path.join('data', 'posts.json'), encoding='utf-8') as f:
        posts = json.load(f)
    return render_template('home.html', posts=posts, faqs=FAQS)


# New Gemini Chatbot endpoint for single-page app


# Local chatbot endpoint (no paid API required)
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '').strip()
    if not user_message:
        return jsonify({"ok": True, "reply": "Please enter a message."})
    reply = local_health_bot(user_message)
    return jsonify({"ok": True, "reply": reply})

if __name__ == '__main__':
    app.run(debug=True)
