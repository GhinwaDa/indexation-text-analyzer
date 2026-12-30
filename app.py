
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

if text.strip():

    # Text analysis
    words = text.split()

    st.write("Number of words:", len(words))
    st.write("Number of characters:", len(text))

    # Preprocessing
    text = text.replace("\r\n", "\n")

    # Chunking
    chunks = text.split("\n\n")

    st.subheader("Document Chunks")
    st.write("Number of chunks:", len(chunks))

    for i in range(len(chunks)):
        st.write("Chunk", i + 1)
        st.write(chunks[i])

    # Indexing
    index = {}

    for i in range(len(chunks)):

        words = chunks[i].lower().split()

        for word in words:

            word = word.strip(".,!?;:")

            if not word:
                continue

            if word not in index:
                index[word] = []

            if i + 1 not in index[word]:
                index[word].append(i + 1)

    st.subheader("Inverted Index")
    st.write(index)

    # Retrieval
    st.subheader("Information Retrieval")

    query = st.text_input("Enter a keyword")

    if st.button("Search"):

        query = query.lower().strip().strip(".,!?;:")

        if query in index:

            locations = index[query]

            st.write("Number of matching chunks:",
                     len(locations))

            for location in locations:

                st.write("Chunk", location)
                st.write(chunks[location - 1])

        else:
            st.write("No matching chunks found.")
