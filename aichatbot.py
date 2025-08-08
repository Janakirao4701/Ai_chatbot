import streamlit as st
import google.generativeai as genai

GEMINI_API_KEY = 'please enter your api key'

genai.configure(api_key= GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")

st.set_page_config(page_title="Gemini Chatbot", layout="centered")
st.title("My Assistant that can tell anything...😊")

if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat(history=[])

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg['role']):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask me anything")

if prompt:
    st.session_state.messages.append({"role": "user","content":prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = st.session_state.chat.send_message(prompt,stream = True)
        full_response = ""
        with st.chat_message("assistant"):
            response_container= st.empty()

            for chunk in response:
                full_response += chunk.text
                response_container.markdown(full_response)
        st.session_state.messages.append({"role": "assistant","content":full_response})
    except Exception as e:
        st.error(f"Error  getting from gemini: {e}")

