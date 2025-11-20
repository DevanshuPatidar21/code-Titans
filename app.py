import streamlit as st
import google.generativeai as genai
from PIL import Image

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Gemini Prototyper Pro",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. AUTOMATIC API SETUP ---
try:
    api_key = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=api_key)
except FileNotFoundError:
    st.error("⚠️ Security Alert: secrets.toml file missing. Please create it!")
    st.stop()

# --- 3. PROFESSIONAL "GLASS & CLEAN" UI STYLING ---
st.markdown("""
    <style>
    /* IMPORT MODERN FONT */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;500;700&display=swap');
    
    /* APP BACKGROUND - Clean Professional Gradient */
    .stApp {
        background: linear-gradient(to bottom right, #f8fafc, #e2e8f0);
        font-family: 'Outfit', sans-serif;
    }

    /* SIDEBAR - Glass Effect */
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }

    /* HEADERS */
    h1, h2, h3 {
        color: #0f172a; /* Dark Slate */
        font-weight: 700;
        letter-spacing: -0.5px;
    }

    /* BUTTONS - Royal Blue Professional */
    div.stButton > button {
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
        color: white;
        border: none;
        padding: 0.7rem 1.5rem;
        font-size: 1rem;
        font-weight: 600;
        border-radius: 8px;
        box-shadow: 0 4px 6px -1px rgba(37, 99, 235, 0.2);
        transition: all 0.3s ease;
        width: 100%;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(37, 99, 235, 0.3);
        background: linear-gradient(135deg, #1d4ed8 0%, #1e40af 100%);
    }

    /* UPLOAD BOX */
    .stFileUploader {
        background-color: lavender;
        border: 2px dashed #cbd5e1;
        border-radius: 12px;
        padding: 20px;
    }

    /* PREVIEW CONTAINER */
    .element-container iframe {
        border-radius: 12px;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
    }
    </style>
    """, unsafe_allow_html=True)

# --- 4. SIDEBAR ---
with st.sidebar:
    st.title("🎨 Code Titans")
    st.caption("Gemini-Powered Design to Code")
    st.markdown("---")
    with st.expander("📖 How to use", expanded=True):
        st.markdown("""
        1. **Draw** your wireframe.
        2. **Snap** a photo.
        3. **Upload** it.
        4. **Deploy** instantly.
        """)
    st.info("⚡ Powered by Gemini 2.5 Flash")
    st.markdown("---")
    st.markdown("Made with ❤️ for GDGOC Hack Day")

# --- 5. MAIN INTERFACE ---
col1, col2 = st.columns([1, 1.5], gap="large")

with col1:
    st.title("#Draw it. Scan it. Ship it.")
    st.markdown("##### Transform hand-drawn sketches into production-ready code instantly.")
    st.write("")
    
    uploaded_file = st.file_uploader("Drop Your Sketch Here", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Your Sketch", use_container_width=True)
        st.write("")
        
        if st.button("⚡ Generate Website Code", type="primary"):
            with st.spinner("🧠 AI is architecting the solution..."):
                try:
                    model = genai.GenerativeModel('gemini-2.5-flash')
                    
                    # --- THE "CORPORATE ARCHITECT" PROMPT ---
                    prompt = """
                    You are a Senior Product Designer at Apple or Stripe.
                    Your goal is to take a rough wireframe and turn it into an AWARD-WINNING, PROFESSIONAL website.

                    ### 1. THE "CORE IDENTITY" RULE (CRITICAL)
                    - **Identify the User's Text:** Look at the drawing. If the user wrote "Code Titans", that is the BRAND NAME.
                    - **Preserve High-Level Intent:** If the user drew a Navbar with "Home, About", keep that navigation structure.
                    - **UPGRADE THE CONTEXT:** - Don't just print "Code Titans" in plain text. Make it a **massive, bold H1 Hero Header**.
                        - Add a professional sub-headline underneath it (e.g., "Code Titans: Building the Digital Future").
                        - If the user wrote "Click Me", change the button text to "Click Me" but style it as a high-conversion call-to-action button.

                    ### 2. THE "NO EMPTY SPACES" RULE (PROFESSIONALISM)
                    - A professional site is never empty.
                    - **Hero Section:** Add a subtle gradient background or a professional Unsplash background image behind the text.
                    - **Feature Grid:** If the drawing has empty space, invent 3 professional "Features" (e.g., "Fast Performance", "Secure", "Scalable") with Icons.
                    - **Footer:** Always add a clean, dark-themed footer with copyright and social links.
                    - **Trust Signals:** Add a "Trusted by" section with placeholder logos if the layout allows.

                    ### 3. VISUAL DESIGN SYSTEM (STRIPE/APPLE STYLE)
                    - **Framework:** Bootstrap 5.3.2.
                    - **Font:** Google Fonts 'Inter' or 'Outfit'.
                    - **Colors:** Use "Royal Professional" palette: 
                        - Primary: Deep Indigo/Blue (#4338ca).
                        - Backgrounds: Off-white/Light Gray (#f8fafc) for sections.
                        - Text: Dark Slate (#0f172a) for readability.
                    - **Components:** - Cards must have `shadow-lg`, `border-0`, and `rounded-4`.
                        - Buttons must have gradients and hover effects.
                    
                    ### 4. IMAGE STRATEGY
                    - **Illustrations:** Do NOT draw with CSS.
                    - **Real Images:** If you see a car/person/computer, use: `<img src="https://source.unsplash.com/featured/?technology,code" class="img-fluid rounded-4 shadow-xl">`.
                    - **Icons:** Use FontAwesome for everything. `<i class="fas fa-rocket"></i>`.

                    ### 5. OUTPUT
                    - Return ONLY raw HTML code starting with `<!DOCTYPE html>`.
                    """
                    
                    response = model.generate_content([prompt, image])
                    generated_code = response.text

                    # --- SMART CLEANER ---
                    generated_code = generated_code.replace("```html", "").replace("```", "")
                    start_index = generated_code.find("<!DOCTYPE html>")
                    if start_index != -1:
                        generated_code = generated_code[start_index:]
                    
                    st.session_state['code'] = generated_code
                    st.success("✨ Professional Build Complete!")
                    
                except Exception as e:
                    st.error(f"An error occurred: {e}")

# --- 6. RESULT DISPLAY ---
with col2:
    if 'code' in st.session_state:
        st.subheader("🖥️ Production Preview")
        with st.container(border=True):
            st.components.v1.html(st.session_state['code'], height=700, scrolling=True)
        
        with st.expander("📄 Source Code"):
            st.code(st.session_state['code'], language='html')
    else:
        # Placeholder for empty state
        st.info("👈 Upload a Sketch to see the Magic happen...")