import streamlit as st
from document_processor import extract_text, split_into_chunks
from vector_store import build_search_index, search_chunks
from qa_engine import generate_answer

st.set_page_config(page_title="Enterprise Document Intelligence", page_icon="📚", layout="wide")
st.title("📚 Enterprise Document Intelligence")
st.caption("Upload documents, ask questions, and get answers grounded in the document content.")

with st.sidebar:
    st.header("Settings")
    use_ollama = st.checkbox("Use local Ollama LLM", value=False)
    ollama_model = st.text_input("Ollama model", value="llama3.2:1b")
    st.markdown("---")
    st.markdown("**How it works**")
    st.write("1. Upload PDF or TXT files.")
    st.write("2. The app extracts and splits the text.")
    st.write("3. Search finds relevant passages.")
    st.write("4. The answer is generated from those passages.")

uploads = st.file_uploader("Upload PDF or TXT documents", type=["pdf", "txt"], accept_multiple_files=True)

if uploads:
    all_chunks = []
    for uploaded in uploads:
        try:
            text = extract_text(uploaded.getvalue(), uploaded.name)
            chunks = split_into_chunks(text, source=uploaded.name)
            all_chunks.extend(chunks)
            st.success(f"Loaded {uploaded.name}: {len(chunks)} text chunks")
        except Exception as exc:
            st.error(f"Could not read {uploaded.name}: {exc}")

    if all_chunks:
        index = build_search_index(all_chunks)
        st.session_state["chunks"] = all_chunks
        st.session_state["index"] = index
        st.info(f"Ready to search across {len(uploads)} uploaded document(s).")

if "chunks" in st.session_state and st.session_state["chunks"]:
    st.subheader("Ask your documents")
    question = st.text_input("Enter a question about the uploaded documents")
    if st.button("Get answer", type="primary", disabled=not question.strip()):
        matches = search_chunks(question, st.session_state["index"], st.session_state["chunks"], top_k=4)
        answer, mode = generate_answer(question, matches, use_ollama, ollama_model)
        st.markdown("### Answer")
        st.write(answer)
        st.caption(f"Answer method: {mode}")
        with st.expander("View supporting passages"):
            for i, item in enumerate(matches, 1):
                st.markdown(f"**{i}. Source: {item['source']} · Relevance: {item['score']:.3f}**")
                st.write(item["text"])
else:
    st.info("Upload at least one PDF or TXT file to begin.")
