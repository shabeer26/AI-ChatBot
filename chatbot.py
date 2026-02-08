import streamlit as st
import google.generativeai as genai


if "chat_data" not in st.session_state:
    st.session_state.chat_data = []



genai.configure(api_key="AIzaSyACZ6x_IH4ofUrs2Rxt9m_iyUOs-g0nmME")

model = genai.GenerativeModel("gemini-2.5-flash")

st.header("MY AiBOT 💀")

st.subheader("ANY DOUBT!!!")

user_input = st.chat_input("ANY DOUBT")

if user_input :
    st.session_state.chat_data.append({"role":"user","content":"🤡" + user_input})
    responce = model.generate_content(user_input)

    st.session_state.chat_data.append({"role":"assistant","content":"💀" + responce.text })


for msg in st.session_state.chat_data:
    with st.chat_message(msg["role"]):
        st.success(msg["content"])

