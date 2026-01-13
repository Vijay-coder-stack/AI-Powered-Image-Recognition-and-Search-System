from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env

import streamlit as st
import os
from PIL import Image
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel('gemini-1.5-flash')

# Function to load OpenAI model and get response
def get_gemini_response(input, image):
    if input != "":
        response = model.generate_content([input, image])
        parts = response.candidates[0].content.parts
        text = ' '.join(part.text for part in parts)
        return text

# Default biography text
default_bio = "name,age,dob,achievements"

# Initialize Streamlit app with custom CSS for title color
st.set_page_config(page_title="Gemini Image Demo")
st.markdown(
    """
    <style>
    .title {
        color: #FF6347;  /* Tomato red color */
        font-size: 36px;
        font-weight: bold;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Add colorful title using custom HTML
st.markdown('<div class="title">SNAP SEARCH</div>', unsafe_allow_html=True)

# Set default biography in the input prompt
input = st.text_input("Input Prompt", default_bio, key="input")
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png", "jfif"])

# Hide the input box after submission
if st.session_state.get('submit_clicked', False):
    input = default_bio  # Keep default bio text as input if already submitted
    st.text_input("Input Prompt", value=input, disabled=True)  # Disable input field

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image.")

submit = st.button("Tell me about the image")
# If the button is clicked
if submit:
    st.session_state.submit_clicked = True  # Store the fact that the button was clicked
    response = get_gemini_response(input, image)
    st.subheader("The Response is")
    st.write(response)
