
import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq
from prompts import PROMPT_TEMPLATES

# Load API key
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Page configuration
st.set_page_config(
    page_title="AI Writing Assistant",
    page_icon="✍️",
    layout="wide"
)

# Application title
st.title("✍️ AI Writing Assistant")
st.write("Generate blogs, emails, code explanations and social media posts using AI.")

# Sidebar settings
st.sidebar.header("Settings")

task = st.sidebar.selectbox(
    "Choose your task",
    list(PROMPT_TEMPLATES.keys())
)

temperature = st.sidebar.slider(
    "Creativity Level",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.1
)

output_format = st.sidebar.selectbox(
    "Output Format",
    ["Plain Text", "Markdown"]
)

# User input
st.subheader(task)

user_input = st.text_area(
    "Enter your topic, requirements or code:",
    height=180,
    placeholder="Enter your content here..."
)

# Generate button
if st.button("Generate Content", type="primary"):

    if not user_input.strip():
        st.warning("Please enter some input.")

    else:
        prompt = PROMPT_TEMPLATES[task].format(
            user_input=user_input
        )

        if output_format == "Markdown":
            prompt += "\nFormat your response using Markdown."

        else:
            prompt += "\nUse plain text without Markdown formatting."

        try:
            with st.spinner("Generating content..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=temperature
                )

                result = response.choices[0].message.content

            st.subheader("Generated Output")
            st.markdown(result)

            st.download_button(
                "Download Output",
                data=result,
                file_name="generated_content.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Error generating content: {e}")
