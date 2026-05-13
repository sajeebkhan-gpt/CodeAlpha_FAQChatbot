# CodeAlpha FAQ Chatbot

A modern AI Learning FAQ Chatbot built using Python Flask and Natural Language Processing for the CodeAlpha Artificial Intelligence Internship.

This chatbot answers beginner-friendly questions about Artificial Intelligence, Machine Learning, Deep Learning, Data Science, NLP, Computer Vision, Python for AI, and AI career paths.

It uses a fixed FAQ dataset and matches user questions with the most relevant FAQ using TF-IDF Vectorization and Cosine Similarity.

---

## Project Preview

![FAQ Chatbot Preview](screenshots/faq-chatbot-preview.png)

---

## Features

- AI learning FAQ chatbot
- Answers questions from a fixed FAQ dataset
- NLP-based question matching
- TF-IDF Vectorization
- Cosine Similarity
- Similarity threshold with fallback response
- Modern responsive chat interface
- User and bot message bubbles
- Suggested question buttons
- Bot typing animation
- Timestamp for messages
- Clear chat button

---

## Technologies Used

- Python
- Flask
- Scikit-learn
- HTML
- CSS
- JavaScript

---

## How It Works

1. User enters a question.
2. The chatbot compares the question with FAQ questions.
3. TF-IDF converts text into numerical form.
4. Cosine Similarity finds the closest FAQ question.
5. The chatbot returns the most relevant answer.
6. If no good match is found, it shows a fallback message.

---

## Folder Structure

```text
CodeAlpha_FAQChatbot/
│
├── app.py
├── faq_data.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
└── screenshots/
    └── faq-chatbot-preview.png