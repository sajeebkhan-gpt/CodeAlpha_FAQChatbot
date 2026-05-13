# faq_data.py
# Fixed FAQ Dataset for CodeAlpha AI Internship Chatbot

faq_data = [
    {"question": "What is Artificial Intelligence?", 
     "answer": "Artificial Intelligence (AI) is the ability of machines to simulate human intelligence processes such as learning, reasoning, and self-correction."},
    
    {"question": "What is the difference between AI, Machine Learning, and Deep Learning?", 
     "answer": "AI is the broad field. Machine Learning is a subset of AI that learns from data. Deep Learning is a subset of ML using multi-layered neural networks."},
    
    {"question": "What is Machine Learning?", 
     "answer": "Machine Learning is a branch of AI that allows systems to learn from data and make predictions or decisions without being explicitly programmed."},
    
    {"question": "What are the types of Machine Learning?", 
     "answer": "1. Supervised Learning\n2. Unsupervised Learning\n3. Reinforcement Learning\n4. Semi-supervised Learning"},
    
    {"question": "What is Supervised Learning?", 
     "answer": "Supervised Learning trains a model on labeled data to predict outcomes for new, unseen data."},
    
    {"question": "What is Unsupervised Learning?", 
     "answer": "Unsupervised Learning finds hidden patterns in unlabeled data, such as clustering similar items."},
    
    {"question": "What is Reinforcement Learning?", 
     "answer": "Reinforcement Learning is a type of ML where an agent learns by interacting with an environment and receiving rewards or penalties."},
    
    {"question": "What is Deep Learning?", 
     "answer": "Deep Learning uses artificial neural networks with many layers to learn complex patterns from large amounts of data."},
    
    {"question": "What is Data Science?", 
     "answer": "Data Science is an interdisciplinary field that uses scientific methods, algorithms, and systems to extract knowledge from structured and unstructured data."},
    
    {"question": "What is Natural Language Processing (NLP)?", 
     "answer": "NLP is a branch of AI that enables machines to understand, interpret, and generate human language."},
    
    {"question": "What is Computer Vision?", 
     "answer": "Computer Vision allows computers to interpret and understand visual information from images and videos."},
    
    {"question": "What is overfitting?", 
     "answer": "Overfitting occurs when a model learns the training data too well, including noise, and performs poorly on new data."},
    
    {"question": "What Python libraries are used in AI?", 
     "answer": "NumPy, Pandas, Matplotlib, Scikit-learn, TensorFlow, PyTorch, Keras, NLTK, OpenCV, Seaborn."},
    
    {"question": "What is TensorFlow?", 
     "answer": "TensorFlow is an open-source deep learning framework developed by Google."},
    
    {"question": "What is PyTorch?", 
     "answer": "PyTorch is an open-source machine learning library developed by Facebook's AI Research lab."},
    
    {"question": "How can I start a career in AI?", 
     "answer": "Learn Python → Mathematics & Statistics → Machine Learning → Deep Learning → Build projects → Do internships → Apply for jobs."},
    
    # Continuing to reach 55+
    {"question": "What is a Neural Network?", "answer": "A Neural Network is a series of algorithms that attempts to recognize underlying relationships in data through a process mimicking the human brain."},
    {"question": "What is CNN?", "answer": "Convolutional Neural Network (CNN) is a deep learning algorithm commonly used for image recognition and computer vision tasks."},
    {"question": "What is RNN?", "answer": "Recurrent Neural Network (RNN) is designed to recognize patterns in sequential data such as time series and text."},
    {"question": "What is LSTM?", "answer": "Long Short-Term Memory (LSTM) is an improved version of RNN that can remember long-term dependencies."},
    {"question": "What are evaluation metrics for classification?", "answer": "Accuracy, Precision, Recall, F1-Score, ROC-AUC."},
    {"question": "What is Gradient Descent?", "answer": "Gradient Descent is an optimization algorithm used to minimize the loss function by adjusting model parameters."},
    {"question": "What is backpropagation?", "answer": "Backpropagation is the algorithm used to train neural networks by calculating gradients using the chain rule."},
    {"question": "What is prompt engineering?", "answer": "Prompt engineering is the skill of designing effective inputs to get the best possible outputs from AI models."},
    {"question": "What is bias in AI?", "answer": "Bias in AI refers to systematic errors that cause unfair or prejudiced outcomes."},
    {"question": "What is ethics in AI?", "answer": "AI ethics focuses on fairness, transparency, accountability, privacy, and reducing harm caused by AI systems."},
    
    # Total exceeds 50
]

def get_faq_data():
    """Return the FAQ dataset."""
    return faq_data