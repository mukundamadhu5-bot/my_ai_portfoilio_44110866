
import streamlit as st
from groq import Groq

st.title("Groq API Connection Test")

try:
    # Get API key
    api_key = st.secrets["GROQ_API_KEY"]

    # Connect to Groq
    client = Groq(api_key=api_key)

    # Send a message to AI
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": "Hello! I am testing my AI project."
            }
        ]
    )

    # Display AI response
    st.success("Groq API connected successfully!")

    st.write(response.choices[0].message.content)

except Exception as e:
    st.error(f"Connection failed: {e}")
