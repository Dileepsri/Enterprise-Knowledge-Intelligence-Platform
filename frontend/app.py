import uuid
import requests
import streamlit as st

FASTAPI_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Knowledge Operations Platform",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Knowledge Operations Platform")

# ---------------- Session State ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

# Generate one session ID per browser session
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# ---------------- Sidebar ---------------- #

with st.sidebar:

    st.header("📁 Upload Documents")

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        if st.button("Upload Documents"):

            files = []

            for uploaded_file in uploaded_files:

                files.append(
                    (
                        "files",
                        (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf"
                        )
                    )
                )

            with st.spinner("Uploading and indexing documents..."):

                response = requests.post(
                    f"{FASTAPI_URL}/api/v1/documents/upload",
                    files=files
                )

            if response.status_code == 200:

                st.success("✅ Documents uploaded successfully!")

                st.json(response.json())

            else:

                st.error(response.text)

# ---------------- Chat History ---------------- #

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- Chat ---------------- #

question = st.chat_input(
    "Ask anything about your uploaded documents..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.spinner("Thinking..."):

        response = requests.post(
            f"{FASTAPI_URL}/api/v1/chat",
            json={
                "session_id": st.session_state.session_id,
                "question": question
            }
        )

    if response.status_code == 200:

        data = response.json()

        answer = data["answer"]

        if data.get("sources"):

            answer += "\n\n---\n\n### 📄 Sources\n"

            for source in data["sources"]:

                answer += (
                    f"- **{source['source']}** "
                    f"(Chunk {source['chunk']})\n"
                )

    else:

        answer = response.text

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    with st.chat_message("assistant"):
        st.markdown(answer)