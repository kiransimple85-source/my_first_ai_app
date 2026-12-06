
import os
import streamlit as st
from groq import Groq

# EASY SETTINGS: Change these whenever you want
APP_TITLE = "My AI Writing Assistant"
MODEL = "openai/gpt-oss-20b"

# Website settings
st.set_page_config(page_title=APP_TITLE, page_icon="🤖")

st.title("🤖 " + APP_TITLE)
st.write("Your personal AI assistant. Choose a task and enter your text.")

# Choose what the AI should do
task = st.selectbox(
    "Choose your task",
    ["Summarize", "Translate to Hindi", "Write an Email"]
)

# Text box
user_text = st.text_area(
    "Enter your text here",
    height=180,
    placeholder="Type or paste your text here..."
)

# Go button
if st.button("Go", type="primary"):

    if not user_text.strip():
        st.warning("Please enter some text first.")

    else:
        # Read the secret key from the environment
        api_key = os.environ.get("GROQ_API_KEY")

        if not api_key:
            st.error(
                "Groq API key is missing. "
                "Please add GROQ_API_KEY in Render settings."
            )

        else:
            # Give the AI its instructions
            prompts = {
                "Summarize": "Summarize the following text in simple English.",
                "Translate to Hindi": "Translate the following text into Hindi.",
                "Write an Email": (
                    "Write a professional email based on the following text."
                )
            }

            try:
                client = Groq(api_key=api_key)

                with st.spinner("AI is thinking..."):

                    response = client.chat.completions.create(
                        model=MODEL,
                        messages=[
                            {
                                "role": "system",
                                "content": "You are a helpful AI assistant."
                            },
                            {
                                "role": "user",
                                "content": prompts[task] + "\n\n" + user_text
                            }
                        ],
                        temperature=0.7
                    )

                answer = response.choices[0].message.content

                st.subheader("AI Answer")
                st.write(answer)

            except Exception:
                st.error(
                    "Sorry, something went wrong while contacting AI. "
                    "Please try again."
                )
