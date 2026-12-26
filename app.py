
import streamlit as st

st.title("Text Analysis Tool")

st.write("Enter a text to perform a simple analysis.")

text = st.text_area("Enter your text")

if st.button("Analyse"):

    words = text.split()

    st.write("Number of words:", len(words))

    st.write("Number of characters:", len(text))
