import streamlit as st
import pickle

model = pickle.load(open("model.pkl","rb"))
vectorizer = pickle.load(open("vectorizer.pkl","rb"))

st.title("Review Sentiment Analyzer")

review = st.text_area("Enter Review")

if st.button("Predict"):
    vec = vectorizer.transform([review])
    pred = model.predict(vec)
    
    if pred[0] == 1:
        st.success("Positive Review 😊")
    else:
        st.error("Negative Review 😞")