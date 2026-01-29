import json
import re
import string
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- Simple Preprocessing ---
def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text).strip()
    return text

# --- Load FAQs ---
with open("faqs.json", "r") as f:
    faqs = json.load(f)

# If your JSON has "topic" field, handle it
if isinstance(faqs, dict) and "faqs" in faqs:
    topic = faqs.get("topic", "General FAQs")
    faqs = faqs["faqs"]
else:
    topic = "Customer Service FAQs"

faq_questions = [faq["question"] for faq in faqs]
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform([preprocess(q) for q in faq_questions])

def get_best_answer(user_query):
    user_vec = vectorizer.transform([preprocess(user_query)])
    similarities = cosine_similarity(user_vec, faq_vectors)
    best_match_idx = similarities.argmax()
    return faqs[best_match_idx]["answer"]

# --- Streamlit UI ---
st.title("FAQ Chatbot 🗨️")

# Show topic heading
st.header(f"Chatbot for: {topic}")

st.write("Ask me anything from the FAQs below:")
for q in faq_questions:
    st.write("-", q)

user_input = st.text_input("Your Question:")
if user_input:
    answer = get_best_answer(user_input)
    st.success(f"Bot: {answer}")