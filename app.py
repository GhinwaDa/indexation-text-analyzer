
import streamlit as st

st.title("Text Analysis Tool")

st.write("Enter a text or upload a text file.")

uploaded_file = st.file_uploader(
    "Upload a text file", type=["txt"]
)

if uploaded_file is not None:
    text = uploaded_file.getvalue().decode("utf-8")
else:
    text = st.text_area("Enter your text")

if st.button("Analyse"):

    words = text.split()

    st.write("Number of words:", len(words))
    st.write("Number of characters:", len(text))

    text = text.replace("\r\n", "\n")
    chunks = text.split("\n\n")

    st.subheader("Document Chunks")

    st.write("Number of chunks:", len(chunks))

    for i in range(len(chunks)):
        st.write("Chunk", i + 1)
        st.write(chunks[i])
