import streamlit as st
import google.generativeai as genai
from PIL import Image

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Gemini Rapid Prototyper",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. AUTOMATIC API SETUP ---
try:
    # Tries to load the key from .streamlit/secrets.toml
    api_key = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=api_key)
except FileNotFoundError:
    st.error("⚠️ Security Alert: secrets.toml file missing. Please create it!")
    st.stop()

# --- 3. CUSTOM CSS ---
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        font-weight: bold;
        background-color: #4285F4;
        color: white;
    }
    .stButton>button:hover {
        background-color: #3367D6;
        color: white;
        border: none;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 4. SIDEBAR ---
with st.sidebar:
    # REMOVED THE BROKEN IMAGE LINE
    st.title("✨ Gemini Prototyper")  # Added the sparkle emoji here instead
    st.caption("Built for GDGOC Hack Day")
    st.markdown("---")
    st.markdown("### 📖 How to use")
    st.markdown("1. Draw your idea on paper.")
    st.markdown("2. Take a clear photo.")
    st.markdown("3. Upload it here.")
    st.markdown("4. Watch Gemini write the code!")
    st.info("Powered by Gemini 1.5 Pro")

# --- 5. MAIN INTERFACE ---
col1, col2 = st.columns([1, 2])

with col1:
    st.title("🎨 Draw-to-Code")
    st.markdown("### Turn napkin sketches into working websites.")
    
    uploaded_file = st.file_uploader("Upload your wireframe", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Your Design", use_container_width=True)
        
        # THE "MAGIC" BUTTON
        if st.button("✨ Generate Website", type="primary"):
            with st.spinner("🤖 Gemini is analyzing your drawing and writing code..."):
                try:
                    # --- THE ENGINE ---
                    model = genai.GenerativeModel('gemini-2.5-pro')
                    
                    # --- THE MASTER PROMPT ---
                    prompt = """
                    You are an expert Senior Frontend Engineer and UI/UX Designer. 
                    Your mission is to convert a hand-drawn wireframe into a pixel-perfect, production-ready HTML file.

                    ### 1. ANALYSIS PHASE (Internal Monologue)
                    - First, scan the image to understand the layout structure (Header, Main Content, Footer).
                    - Identify the grid system (rows and columns).
                    - Detect UI components (Navigation, Buttons, Input fields, Cards).
                    - Read all visible text using OCR and prepare to use it exactly.

                    ### 2. TECHNICAL STACK (Strict Constraints)
                    - Use **Bootstrap 5.3.2** via CDN for the main grid and styling.
                    - Use **FontAwesome 6.4.0** via CDN for any icons (e.g., user icon, search icon, smiley face).
                    - Use **Google Fonts** (Import 'Poppins' or 'Inter') for a modern look.

                    ### 3. VISUAL & LAYOUT RULES
                    - **Layout:** Strictly follow the spatial arrangement. If an element is on the left, put it in a `col-md-6` on the left.
                    - **Spacing:** Use Bootstrap spacing classes (e.g., `mt-5`, `p-4`, `gap-3`) to create breathing room. 
                    - **Components:** - Buttons should be rounded, with shadows (`btn btn-primary shadow-sm`).
                        - Input fields should be modern (`form-control form-control-lg`).
                        - Cards should have borders and soft shadows (`card shadow-sm border-0`).
                    - **The "Sketch" Rule:** Do NOT try to draw complex objects (like cars, people, logos, or illustrations) using CSS shapes. 
                        - INSTEAD: Use a placeholder image tag: `<img src="https://placehold.co/600x400?text=Description" class="img-fluid rounded">`.
                        - Example: If you see a car, generate `<img src="https://placehold.co/600x400?text=Car+Image">`.

                    ### 4. OUTPUT FORMAT
                    - Return ONLY the raw HTML code.
                    - Start immediately with `<!DOCTYPE html>`.
                    - Do NOT wrap the code in markdown (```html). 
                    - Do NOT include any explanation or text before/after the code.
                    """
                    
                    response = model.generate_content([prompt, image])
                    generated_code = response.text

                    # --- SMART CLEANER (Fixes the <lang> tag issue) ---
                    generated_code = generated_code.replace("```html", "").replace("```", "")
                    start_index = generated_code.find("<!DOCTYPE html>")
                    if start_index != -1:
                        generated_code = generated_code[start_index:]
                    
                    # Store code in session state
                    st.session_state['code'] = generated_code
                    st.success("Done! Code generated successfully.")
                    
                except Exception as e:
                    st.error(f"An error occurred: {e}")

# --- 6. RESULT DISPLAY ---
with col2:
    if 'code' in st.session_state:
        st.subheader("🌐 Live Preview")
        st.components.v1.html(st.session_state['code'], height=600, scrolling=True)
        
        with st.expander("📝 View Source Code"):
            st.code(st.session_state['code'], language='html')
    else:
        st.info("👈 Upload an image on the left to get started!")