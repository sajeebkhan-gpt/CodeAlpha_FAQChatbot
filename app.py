# app.py
# CodeAlpha FAQ Chatbot - Main Flask Application

from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from faq_data import get_faq_data
import datetime

app = Flask(__name__)

# Load FAQ data
faq_list = get_faq_data()
questions = [item["question"] for item in faq_list]
answers = [item["answer"] for item in faq_list]

# TF-IDF Vectorizer
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(questions)

def get_best_response(user_query, threshold=0.3):
    """Return best matching answer using cosine similarity."""
    if not user_query or not user_query.strip():
        return "Please ask a question related to AI."
    
    query_vec = vectorizer.transform([user_query])
    similarities = cosine_similarity(query_vec, tfidf_matrix).flatten()
    best_index = np.argmax(similarities)
    best_score = similarities[best_index]
    
    if best_score >= threshold:
        return answers[best_index]
    else:
        return "Sorry, I could not find a good answer. Please ask another AI-related question."

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_response', methods=['POST'])
def get_response():
    user_message = request.json.get('message', '').strip()
    response_text = get_best_response(user_message)
    timestamp = datetime.datetime.now().strftime("%H:%M")
    
    return jsonify({
        "response": response_text,
        "timestamp": timestamp
    })

if __name__ == '__main__':
    print("🚀 CodeAlpha_FAQChatbot is running at http://127.0.0.1:5000")
    app.run(debug=True)