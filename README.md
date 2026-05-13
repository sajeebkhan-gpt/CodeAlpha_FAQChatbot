  # CodeAlpha_FAQChatbot

**AI Learning FAQ Chatbot** for CodeAlpha Artificial Intelligence Internship.

## Project Overview
A beginner-friendly FAQ chatbot that answers questions related to Artificial Intelligence, Machine Learning, Deep Learning, Data Science, NLP, Computer Vision, and AI career guidance.

## Features
- 55+ carefully selected AI-related FAQs
- TF-IDF + Cosine Similarity matching
- Modern, responsive chat interface
- Suggested question buttons
- Bot typing animation
- Message timestamps
- Clear chat functionality
- Fallback response when no good match is found

## Technologies Used
- **Backend**: Python + Flask
- **NLP**: scikit-learn (TfidfVectorizer + cosine_similarity)
- **Frontend**: HTML5, CSS3, JavaScript
- No external AI APIs used

## NLP Approach
The chatbot converts all FAQ questions and user input into TF-IDF vectors and uses cosine similarity to find the most relevant answer.

## Folder Structure
(See project structure above)

## Installation Steps
```bash
# 1. Clone or download the project
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
python app.py