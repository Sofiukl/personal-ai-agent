import streamlit as st
import json
import datetime
from apscheduler.schedulers.background import BackgroundScheduler
from dotenv import load_dotenv

load_dotenv()

from graph import graph
from langchain_core.messages import HumanMessage, AIMessage

# Initialize agent
@st.cache_resource
def get_agent():
    return graph.compile()

agent = get_agent()


# Page config
st.set_page_config(
    page_title="Sofikul's Daily Assistant",
    page_icon="🤖",
    layout="centered"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "langchain_messages" not in st.session_state:
    st.session_state.langchain_messages = []


# Header
st.markdown("""<h2 style="text-align: center; color: green;">🤖 Sofikul's Daily Assistant</h2>""", unsafe_allow_html=True)
st.markdown("""<p style="text-align: center; color: gray; font-size: 12px;">Sofikul's AI-powered daily task assistant</p>""", unsafe_allow_html=True)

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Convert to LangChain message
    user_message = HumanMessage(content=prompt)
    
    # Get response from agent
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Invoke agent with conversation history
                result = agent.invoke({
                    "messages": st.session_state.langchain_messages + [user_message]
                })
                
                # Update LangChain messages
                st.session_state.langchain_messages = result["messages"]
                
                # Get assistant's response
                assistant_response = result["messages"][-1].content
                
                # Display response
                st.markdown(assistant_response)
                
                # Add to chat history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": assistant_response
                })
                
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg
                })


# Sidebar with clear chat option
with st.sidebar:
    st.markdown("<h2>💡 Tips</h2>", unsafe_allow_html=True)
    st.markdown(
        """
        <ul style="list-style-type: disc; padding-left: 10px;">
            <li>Create todos with due dates</li>
            <li>List tomorrow's work</li>
            <li>Update existing tasks</li>
            <li>Ask questions naturally</li>
        </ul>
        """
        ,
        unsafe_allow_html=True
    )
    st.divider()
    if st.button("Clear Chat", type="secondary", icon="🗑️", width="stretch"):
        st.session_state.messages = []
        st.session_state.langchain_messages = []
        st.rerun()

