import streamlit as st
import os
import tempfile
from rag import load_pdfs, split_documents, create_vectorstore, load_vectorstore, get_answer

st.set_page_config(page_title="KnowledgeAI", page_icon="🧠", layout="wide")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None
if "uploaded_books" not in st.session_state:
    st.session_state.uploaded_books = []

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
.stApp { font-family: 'Inter', sans-serif !important; }
.stApp > header { background: transparent !important; }
.block-container { padding-top: 2rem !important; max-width: 900px !important; }
h1, h2, h3 { font-weight: 700 !important; }
div[data-testid="stSidebar"] { background: linear-gradient(180deg, #f8fafc, #f1f5f9) !important; }
div[data-testid="stSidebar"] > div { padding-top: 1rem !important; }
.stTextArea > div > div > textarea {
    border-radius: 12px !important;
    border: 2px solid #e2e8f0 !important;
    padding: 16px !important;
    font-size: 1rem !important;
    transition: border-color 0.2s !important;
}
.stTextArea > div > div > textarea:focus {
    border-color: #2563EB !important;
    box-shadow: 0 0 0 3px rgba(37,99,235,0.1) !important;
}
.stButton > button {
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1.5rem !important;
    transition: all 0.2s !important;
}
.stButton > button:hover { transform: translateY(-1px); box-shadow: 0 4px 12px rgba(37,99,235,0.25) !important; }
.stDownloadButton > button { border-radius: 10px !important; }
.stExpander { border-radius: 12px !important; border: 1px solid #e2e8f0 !important; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 🧠 KnowledgeAI")
    st.caption("Your Intelligent Document Assistant")
    st.markdown("---")

    uploaded_files = st.file_uploader(
        "📄 Upload PDF Books",
        type=["pdf"],
        accept_multiple_files=True,
        key="pdf_uploader",
        help="Upload one or more PDF files"
    )

    if uploaded_files:
        temp_dir = tempfile.mkdtemp()
        pdf_paths = []
        for uploaded_file in uploaded_files:
            file_path = os.path.join(temp_dir, uploaded_file.name)
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getvalue())
            pdf_paths.append(file_path)
            if uploaded_file.name not in st.session_state.uploaded_books:
                st.session_state.uploaded_books.append(uploaded_file.name)

        with st.spinner("Processing PDFs..."):
            documents = load_pdfs(pdf_paths)
            chunks = split_documents(documents)
            if not chunks:
                st.error("No text found. PDF may be scanned/image-based.")
            else:
                st.session_state.vectorstore = create_vectorstore(chunks, "vectorstore")
                st.success(f"✅ {len(uploaded_files)} PDF(s) processed — {len(chunks)} chunks")

    st.markdown("---")
    st.markdown("**📚 Your Library**")
    if st.session_state.uploaded_books:
        for book in st.session_state.uploaded_books:
            st.markdown(f"📄 {book}")
    else:
        st.caption("No documents uploaded yet")

    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()
    with c2:
        if st.session_state.chat_history:
            chat_text = "\n\n".join([
                f"Q: {c['question']}\nA: {c['answer']}"
                for c in st.session_state.chat_history
            ])
            st.download_button("📥 Export", data=chat_text, file_name="chat.txt", mime="text/plain", use_container_width=True)

# Main
st.markdown("<h1 style='text-align:center; margin-bottom:4px'>🧠 KnowledgeAI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#64748b; margin-top:0'>Ask anything about your uploaded documents</p>", unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

# Chat display
for chat in st.session_state.chat_history:
    with st.chat_message("user"):
        st.markdown(f"**{chat['question']}**")
    with st.chat_message("assistant"):
        st.markdown(chat["answer"])
        if chat.get("sources"):
            with st.expander("📎 Sources"):
                for src in chat["sources"]:
                    st.markdown(f"**{src['source']}** — Page {src['page']}")
                    st.caption(src["content"])

# Input
if prompt := st.chat_input("Ask anything about your documents..."):
    if not st.session_state.vectorstore:
        st.warning("⚠️ Please upload PDF documents first!")
    else:
        with st.chat_message("user"):
            st.markdown(f"**{prompt}**")
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                result = get_answer(prompt, st.session_state.vectorstore)
                st.markdown(result["answer"])
                if result["sources"]:
                    with st.expander("📎 Sources"):
                        for src in result["sources"]:
                            st.markdown(f"**{src['source']}** — Page {src['page']}")
                            st.caption(src["content"])
            st.session_state.chat_history.append({
                "question": prompt,
                "answer": result["answer"],
                "sources": result["sources"]
            })