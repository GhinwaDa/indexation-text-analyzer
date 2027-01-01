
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

    query = st.text_input("Enter your question")

    if st.button("Search"):

        query_words = query.lower().split()

        stop_words = ["what", "is", "a", "an", "the",
                      "of", "in", "and", "how", "does",
                      "do", "to", "are", "can"]

        locations = []

        for word in query_words:

            word = word.strip(".,!?;:")

            if word not in stop_words:

                if word in index:

                    for location in index[word]:

                        if location not in locations:
                            locations.append(location)

                if locations:

            st.write("Number of matching chunks:",
                     len(locations))

            retrieved_chunks = []

            for location in locations:

                st.write("Chunk", location)
                st.write(chunks[location - 1])

                retrieved_chunks.append(chunks[location - 1])

            # Augmentation
            context = "\n\n".join(retrieved_chunks)

            prompt = f"""Answer the question based on the provided context.
If the answer is not in the context, say so.

Context:
{context}

Question:
{query}
"""

            st.subheader("Augmented Prompt")
            st.write(prompt)

        else:
            st.write("No matching chunks found.")
