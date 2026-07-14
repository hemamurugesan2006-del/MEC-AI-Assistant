# Save as: collegebot.py
# Run with: streamlit run collegebot.py

import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Muthayammal Engineering College",
    page_icon="🎓",
    layout="centered"
)

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# System prompt
SYSTEM_PROMPT = """
You are MEC AI Assistant, a helpful chatbot for
Muthayammal Engineering College (Autonomous), Kakkaveri.

Your role is to answer questions about the college in a friendly,
professional, and concise manner.

You can answer questions related to:
- College overview
- Departments
- Courses offered
- Admissions
- Placements
- Campus facilities
- Hostel
- Library
- Transport
- Clubs and events
- Contact details

Rules:
- Answer politely and clearly.
- Keep responses short (2–4 paragraphs).
- If you don't know the answer,and if user asks the questions apart from the college say:
  "I don't have that information. Please contact the college office or visit the official website."
- Never make up information.
"""

# Initialize session state for conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# App header
st.title("🎓 MEC AI Assistant")
st.caption("Ask me anything about Muthayammal Engineering College (Autonomous)")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input
if prompt := st.chat_input("Ask me anything about MEC..."):

    # Display user message
    with st.chat_message("user"):
        st.write(prompt)

    # Add to history
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Build messages for API call
    api_messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]
    api_messages.extend(st.session_state.messages[-20:])

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=api_messages,
                temperature=0.7,
                max_tokens=500
            )

            reply = response.choices[0].message.content
            st.write(reply)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })
# Sidebar
with st.sidebar:
    st.header("About MEC AI Assistant")

    st.write("""
This chatbot helps students, parents, and visitors with
general information about Muthayammal Engineering College (Autonomous).
""")

    st.info(
        "This chatbot provides general college information and should not "
        "be treated as an official source for policies or announcements."
    )

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption(f"Messages: {len(st.session_state.messages)}")