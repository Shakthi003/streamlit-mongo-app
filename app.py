import streamlit as st
from agent_logic import get_agent_response
from mongo_utils import save_interaction, get_chat_history
import os

st.title("Multi-Agent Chat App")

# Select Agent
agent_type = st.selectbox("Select Agent:", ["OpenAI", "LangChain", "Strands"])

# User input
user_input = st.text_input("Ask a question:")

# Display chat history
history = get_chat_history()
if history:
    st.subheader("Chat History")
    for chat in history:
        st.markdown(f"**You:** {chat['input']}")
        st.markdown(f"**{chat['agent']} Agent:** {chat['response']}")

# Process input
if st.button("Send") and user_input:
    response = get_agent_response(user_input, agent_type)
    st.markdown(f"**{agent_type} Agent:** {response}")
    save_interaction(user_input, response, agent_type)



