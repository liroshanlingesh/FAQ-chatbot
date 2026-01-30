FAQ Chatbot 🤖
📌 Overview
This project is part of my CodeAlpha Internship (Task 2).
I built a FAQ Chatbot using AI techniques that can instantly answer customer service–style questions.
The chatbot uses Python, Streamlit, TF‑IDF, and Cosine Similarity to match user queries with the most relevant FAQ and display the best answer in a clean web interface.

⚙️ Features
- Collects FAQs related to a topic or product (questions and answers).
- Preprocesses text using simple NLP techniques (tokenization, cleaning, etc.).
- Matches user questions with the most similar FAQ using TF‑IDF + Cosine Similarity.
- Displays the best matching answer as a chatbot response.
- Provides a simple chat‑style UI built with Streamlit.
- Easy to extend with multiple FAQ topics (Customer Service, Banking, Education, Healthcare, etc.).

🛠️ Tech Stack
- Python 🐍
- Streamlit 🌐 (for web UI)
- Scikit‑learn 📊 (TF‑IDF + Cosine Similarity)
- JSON (for storing FAQs dataset)

🚀 How to Run
- Clone the repository:
git clone https://github.com/liroshanlingesh/FAQ-chatbot.git
- Navigate to the project folder:
cd FAQ-chatbot
- Install dependencies:
pip install streamlit scikit-learn
- Run the chatbot:
python -m streamlit run chatbot.py
- Open the local URL (usually http://localhost:8501) in your browser.

📂 Project Structure
FAQ-chatbot/
│── chatbot.py      # Main Streamlit app
│── faqs.json       # Dataset of FAQs
│── README.md       # Project documentation



🎥 Demo
Check out my demo video showcasing the code and output in action!

🔗 Links
- GitHub Repository: FAQ Chatbot
- Internship: CodeAlpha

📌 Internship Task Description
Task 2: Chatbot for FAQs
- Collect FAQs related to a topic or product (questions and answers).
- Preprocess text using NLP libraries (tokenize, clean, etc.).
- Match user questions with the most similar FAQ using cosine similarity or intent matching.
- Display the best matching answer as a chatbot response.
- Create a simple chat UI for user interaction.

🏷️ Tags
#AI #Chatbot #Python #Streamlit #Internship #CodeAlpha #MachineLearning #FAQBot #GitHub
