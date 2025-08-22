import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

# --- Page Configuration ---
st.set_page_config(
    page_title="AI SOP Generator (Google Gemini)",
    page_icon="✍️",
    layout="wide"
)

# --- Google Gemini Client Setup --- # CHANGED SECTION
# Load environment variables from the .env file
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# Check if the API key is available
if not api_key:
    st.error("Google API key is not set. Please add it to your .env file as GOOGLE_API_KEY.")
    st.stop() # Stop the app if the key is not found

# Configure the Gemini client
genai.configure(api_key=api_key)


# --- Core Logic: Prompt Engineering Function ---
# This function remains exactly the same.
def create_sop_prompt(full_name, age, country, course, university, background, goals):
    """Constructs the detailed prompt to be sent to the Gemini API."""
    return f"""
    Act as an expert admissions consultant writing a compelling Statement of Purpose for an international student.

    **Student Profile:**
    - Full Name: {full_name}
    - Age: {age}
    - Applying to Country: {country}
    - Desired Course: {course}
    - Applying to University: {university}
    - Educational Background: {background}
    - Future Goals: {goals}

    **Instructions:**
    1.  **Structure:** Write a 5-paragraph SOP.
        -   Paragraph 1: Introduction. Hook the reader, introduce the student ({full_name}), and state their intent to apply for the {course} at {university}.
        -   Paragraph 2: Academic Journey. Detail their educational background ({background}) and connect it to their passion for the {course}.
        -   Paragraph 3: Why this Course and University? Explain specifically why the {course} at {university} is the perfect fit.
        -   Paragraph 4: Future Goals. Describe the student's long-term aspirations ({goals}) and how this program will help them achieve those goals.
        -   Paragraph 5: Conclusion. Summarize the student's motivation and suitability, and express their enthusiasm to contribute to the university community.
    2.  **Tone:** Professional, ambitious, and passionate. Avoid clichés.
    3.  **Output:** Generate the SOP text only. Do not include any headers like "Paragraph 1" or introductory remarks.
    """

# --- Streamlit User Interface ---

# Header
st.title("✍️ AI Statement of Purpose (SOP) Generator")
st.markdown("Powered by Google Gemini")

# Use a form to group all input widgets
with st.form(key='sop_form'):
    st.header("Enter Your Details")

    col1, col2 = st.columns(2)
    
    with col1:
        full_name = st.text_input("Full Name *")
        age = st.number_input("Age *", min_value=15, max_value=100, step=1)
        country = st.text_input("Country Applying To *")
        
    with col2:
        course = st.text_input("Desired Course *")
        university = st.text_input("College/University *")

    background = st.text_area("Educational Background *", height=150)
    goals = st.text_area("Future Goals *", height=150)
    
    submitted = st.form_submit_button("Generate SOP")

# --- Process the Form Submission ---
if submitted:
    if not all([full_name, age, country, course, university, background, goals]):
        st.error("Please fill out all the required fields marked with *")
    else:
        with st.spinner("Generating your SOP with Google Gemini... This might take a moment."):
            try:
                # --- API Call Section --- # CHANGED SECTION
                # 1. Select the Gemini model
                model = genai.GenerativeModel('gemini-1.5-flash') # A fast and capable model
                
                # 2. Create the prompt from the user's input
                prompt = create_sop_prompt(full_name, age, country, course, university, background, goals)
                
                # 3. Call the Gemini API
                response = model.generate_content(prompt)
                
                # 4. Store and display the result
                generated_sop = response.text
                st.session_state['generated_sop'] = generated_sop # Save to session state for download

            except Exception as e:
                # A more specific error check for Gemini's safety filters
                if "response.prompt_feedback" in str(e).lower() or "safety" in str(e).lower():
                    st.error("The request was blocked by Google's safety filters. Please try rephrasing your input, especially in the background and goals sections.")
                else:
                    st.error(f"An unexpected error occurred: {e}")

# --- Display the Output and Download Button ---
if 'generated_sop' in st.session_state:
    st.header("Your Generated SOP")
    
    st.text_area("SOP Draft", st.session_state.generated_sop, height=400)
    
    st.info("Please review and edit this draft carefully. This is an AI-generated text and should be used as a starting point.")

    st.download_button(
        label="Download SOP as .txt",
        data=st.session_state.generated_sop,
        file_name=f"{full_name.replace(' ', '_')}_SOP.txt",
        mime="text/plain"
    )