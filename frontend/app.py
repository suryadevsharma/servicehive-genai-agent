import streamlit as st
import requests
import uuid

# Backend API URL
API_URL = "http://127.0.0.1:8000/api/chat"

st.set_page_config(page_title="GenAI Agent", page_icon="🤖", layout="centered")

st.title("🤖 GenAI Agent System")
st.markdown("This agent can reason, search the web, calculate math, and answer questions from the knowledge base!")

# Initialize session state for chat history and session ID
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    # Generate a unique session ID for memory tracking
    st.session_state.session_id = str(uuid.uuid4())

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message to state
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call Backend API
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                payload = {
                    "query": prompt,
                    "session_id": st.session_state.session_id
                }
                response = requests.post(API_URL, json=payload)
                if response.status_code == 200:
                    data = response.json()
                    bot_reply = data.get("response", "No response received.")
                    st.markdown(bot_reply)
                    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
                else:
                    error_msg = f"Error: Backend returned {response.status_code}\n\nDetails: {response.text}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})
            except requests.exceptions.ConnectionError:
                error_msg = "Error: Could not connect to the backend. Is FastAPI running?"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})
            except Exception as e:
                error_msg = f"An error occurred: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})
