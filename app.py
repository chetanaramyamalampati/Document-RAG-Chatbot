import streamlit as st
from src.document_loader import load_pdf_text
from src.chunker import chunk_text
from src.vector_store import SimpleMemoryStore
from src.rag_chain import answer_question

st.set_page_config(page_title="Document RAG Chatbot", layout="wide")

st.title("Document RAG Chatbot")
st.write("Upload PDFs and ask questions from your documents.")

uploaded_files = st.file_uploader("Upload PDF files", type=["pdf"], accept_multiple_files=True)
question = st.text_input("Ask a question")

if "store" not in st.session_state:
    st.session_state.store = SimpleMemoryStore()

if st.button("Index Documents"):
    if not uploaded_files:
        st.warning("Upload at least one PDF.")
    else:
        all_chunks = []
        for file in uploaded_files:
            text = load_pdf_text(file)
            chunks = chunk_text(text)
            all_chunks.extend(chunks)
        st.session_state.store.add_documents(all_chunks)
        st.success(f"Indexed {len(all_chunks)} chunks.")

if st.button("Ask"):
    if not question:
        st.warning("Enter a question.")
    else:
        context = st.session_state.store.search(question, top_k=3)
        response = answer_question(question, context)
        st.subheader("Answer")
        st.write(response)
        st.subheader("Retrieved Context")
        for item in context:
            st.write(item)
