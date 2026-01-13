from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env

import streamlit as st
import os
from PIL import Image
import google.generativeai as genai
import pyttsx3  # For text-to-speech functionality

# Configure Google Generative AI with API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel('gemini-2.0-flash')

# Function to load Google Generative AI model and get a response
def get_gemini_response(input, image):
    if input != "":
        response = model.generate_content([input, image])
        parts = response.candidates[0].content.parts
        text = ' '.join(part.text for part in parts)
        return text

# Function to convert text to speech with female voice
def speak_response(response_text):
    engine = pyttsx3.init()  # Initialize the pyttsx3 engine
    
    # Get available voices
    voices = engine.getProperty('voices')
    
    # Set the engine to use a female voice
    for voice in voices:
        if "female" in voice.name.lower():  # Searching for a female voice
            engine.setProperty('voice', voice.id)
            break
    
    # Optional: Adjust speech rate (default is 200, try 150 for slower)
    engine.setProperty('rate', 150)
    
    # Speak the response text
    engine.say(response_text)
    engine.runAndWait()  # Run the speech engine

# Default biography text
default_bio = "name,date of birth,profession,native place"

# Function to display welcome page
def welcome_page():
    st.title("AI-Powered Image Recognition and Search System")
    st.write("""
        This is an AI-powered image analysis tool. Please upload an image to get insights.
    """)
    # Button to go to the upload page
    if st.button("Start Uploading"):
        st.session_state.page = "upload"


# Set up page configuration
st.set_page_config(page_title="Snap search")

# Add custom CSS styling for the welcome page
st.markdown(
    """
    <style>
    .title {
        color: blue;  /* Tomato red color */
        font-size: 36px;
        font-weight: bold;
        text-align: left;
    }
   
  
    .stTextInput {
        display: none;
    }
    </style>
    
    """,
    unsafe_allow_html=True
)

# Add colorful title using custom HTML
st.markdown('<div class="title"><h1>AI-POWERED IMAGE ANALYSIS TOOL</h1></div>', unsafe_allow_html=True)

# Set page logic
if 'page' not in st.session_state:
    st.session_state.page = "welcome"

if st.session_state.page == "welcome":
    welcome_page()
elif st.session_state.page == "upload":
    # Image upload page
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png", "jfif"])
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image.")
    
    # Hidden input prompt
    input = st.text_input("Input Prompt", default_bio, key="input", help="Provide details like number of members, shirt colors, each person height.")
    
    # If the button is clicked
    submit = st.button("Tell me about the image")
    if submit:
        response = get_gemini_response(input, image)
        st.subheader("The Response is")
        st.write(response)
        
        # Call the function to speak the response aloud
        speak_response(response)
