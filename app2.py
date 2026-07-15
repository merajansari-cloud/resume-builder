import streamlit as st
import os

# Page Configuration
st.set_page_config(
    page_title="Pro-Level Resume Builder",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- THEME STYLING CONFIGURATOR ---
# We use dynamic CSS injection based on sidebar theme selection to change colors live!
st.sidebar.markdown("## 🎨 App Customizer")
theme_choice = st.sidebar.selectbox(
    "Choose Color Theme",
    ["Midnight Teal", "Ocean Blue", "Royal Violet", "Minimalist Charcoal"]
)

# Theme Styles Dictionary
themes = {
    "Midnight Teal": {
        "bg_gradient": "linear-gradient(135deg, #0f172a 0%, #022c22 100%)",
        "card_bg": "#111827",
        "accent_color": "#0ea5e9",
        "border_color": "#0f766e",
        "header_color": "#14b8a6"
    },
    "Ocean Blue": {
        "bg_gradient": "linear-gradient(135deg, #0f172a 0%, #0b3c5d 100%)",
        "card_bg": "#1e293b",
        "accent_color": "#38bdf8",
        "border_color": "#1d4ed8",
        "header_color": "#60a5fa"
    },
    "Royal Violet": {
        "bg_gradient": "linear-gradient(135deg, #0f172a 0%, #2e1065 100%)",
        "card_bg": "#1e1b4b",
        "accent_color": "#c084fc",
        "border_color": "#6d28d9",
        "header_color": "#d8b4fe"
    },
    "Minimalist Charcoal": {
        "bg_gradient": "linear-gradient(135deg, #18181b 0%, #27272a 100%)",
        "card_bg": "#09090b",
        "accent_color": "#fbbf24",
        "border_color": "#3f3f46",
        "header_color": "#fef08a"
    }
}

selected_theme = themes[theme_choice]

# Inject Dynamic CSS based on Selected Theme
custom_css = f"""
<style>
    /* Main Background & Fonts */
    .stApp {{
        background: {selected_theme["bg_gradient"]};
        color: #f3f4f6 !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }}
    
    /* Styled Header */
    .header-container {{
        background: rgba(255, 255, 255, 0.03);
        border-radius: 16px;
        padding: 30px;
        border: 1px solid {selected_theme["border_color"]};
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.4);
        backdrop-filter: blur(5px);
    }}
    
    .header-title {{
        color: {selected_theme["header_color"]} !important;
        font-size: 42px !important;
        font-weight: 800 !important;
        margin-bottom: 5px !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }}
    
    .header-subtitle {{
        color: #9ca3af !important;
        font-size: 16px !important;
    }}

    /* Card styling for Input Sections */
    .section-card {{
        background-color: {selected_theme["card_bg"]};
        border-radius: 12px;
        padding: 24px;
        border: 1px solid {selected_theme["border_color"]}44;
        margin-bottom: 20px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.25);
    }}
    
    .section-title {{
        color: {selected_theme["accent_color"]};
        font-size: 22px !important;
        font-weight: 700 !important;
        margin-bottom: 18px !important;
        border-bottom: 2px solid {selected_theme["border_color"]}88;
        padding-bottom: 8px;
    }}

    /* Customizing file uploader & buttons */
    div[data-testid="stFileUploader"] {{
        background-color: rgba(255, 255, 255, 0.02);
        border: 2px dashed {selected_theme["border_color"]};
        border-radius: 10px;
        padding: 10px;
    }}

    /* Target inputs for a clean look */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {{
        background-color: rgba(255, 255, 255, 0.04) !important;
        color: #f3f4f6 !important;
        border: 1px solid {selected_theme["border_color"]}aa !important;
        border-radius: 8px !important;
    }}

    .stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {{
        border-color: {selected_theme["accent_color"]} !important;
        box-shadow: 0 0 8px {selected_theme["accent_color"]}55 !important;
    }}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# --- MAIN APP HEADER ---
st.markdown(f"""
    <div class="header-container">
        <div class="header-title">PRO-LEVEL RESUME BUILDER</div>
        <div class="header-subtitle">BCA Semester-V Minor Project Workspace • Active Theme: {theme_choice}</div>
    </div>
""", unsafe_allow_html=True)

# Main Grid Layout (2 Columns)
col1, col2 = st.columns([1.6, 1], gap="large")

with col1:
    # --- PERSONAL DETAILS ---
    st.markdown('<div class="section-card"><div class="section-title">👤 Personal Details</div>', unsafe_allow_html=True)
    name = st.text_input("Full Name *", placeholder="e.g. Meraj Ansari")
    email = st.text_input("Email ID *", placeholder="e.g. name@example.com")
    phone = st.text_input("Phone Number", placeholder="e.g. +91 98895xxxxx")
    address = st.text_input("Address / Location", placeholder="e.g. Lucknow, India")
    st.markdown('</div>', unsafe_allow_html=True)

    # --- ACADEMIC BACKGROUND ---
    st.markdown('<div class="section-card"><div class="section-title">🎓 Academic Background</div>', unsafe_allow_html=True)
    education = st.text_area(
        "Education Details", 
        height=120,
        placeholder="e.g. Bachelor of Computer Applications (BCA)\nKhwaja Moinuddin Chishti Language University, Lucknow (2023 - 2026) | CGPA: 8.2"
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # --- WORK EXPERIENCE & PROJECTS ---
    st.markdown('<div class="section-card"><div class="section-title">💼 Projects & Experience</div>', unsafe_allow_html=True)
    experience = st.text_area(
        "Work / Major & Minor Projects",
        height=140,
        placeholder="e.g. • Automated Resume Builder App (Minor Project): Developed a web application using Streamlit and Python for automated resume configuration, enhancing responsive data accessibility."
    )
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    # --- PROFILE PHOTO MODULE ---
    st.markdown('<div class="section-card"><div class="section-title">📸 Profile Photo</div>', unsafe_allow_html=True)
    uploaded_photo = st.file_uploader("Upload your professional photo", type=["jpg", "png", "jpeg"])
    
    if uploaded_photo is not None:
        # Display the uploaded photo with professional styling
        st.markdown("<p style='color: #9ca3af; font-size: 13px; text-align: center; margin-bottom: 5px;'>Photo Preview:</p>", unsafe_allow_html=True)
        col_img_left, col_img_mid, col_img_right = st.columns([1, 2, 1])
        with col_img_mid:
            st.image(uploaded_photo, use_container_width=True, caption="Uploaded Image")
        st.success("Photo loaded successfully! (Note: Plain .txt formats do not embed binary images, but the layout structure below registers this inclusion.)")
    else:
        st.info("Upload a photo to preview it live inside your app profile.")
    st.markdown('</div>', unsafe_allow_html=True)

    # --- TECHNICAL SKILLSET ---
    st.markdown('<div class="section-card"><div class="section-title">⚡ Technical Skillset</div>', unsafe_allow_html=True)
    skills = st.text_area(
        "Core Skills",
        height=100,
        placeholder="e.g. Python, Streamlit Web Framework, Git, GitHub, HTML, CSS, SQL"
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # --- ACTIONS & GENERATION ---
    st.markdown('<div class="section-card"><div class="section-title">📥 Actions</div>', unsafe_allow_html=True)
    
    # Template Generation logic
    photo_status = "Included [Binary Saved on Application Server]" if uploaded_photo is not None else "Not Provided"
    
    resume_template = f"""======================================================================
                         {name.upper() if name else "YOUR NAME"}
======================================================================
Email: {email if email else "N/A"} | Phone: {phone if phone else "N/A"}
Location: {address if address else "N/A"}
Profile Photo: {photo_status}

----------------------------------------------------------------------
PROFESSIONAL SUMMARY
----------------------------------------------------------------------
Highly motivated and goal-oriented individual looking to leverage academic 
foundations in Computer Applications to drive automated design solutions.

----------------------------------------------------------------------
EDUCATION
----------------------------------------------------------------------
{education if education else "No educational details provided."}

----------------------------------------------------------------------
TECHNICAL SKILLS
----------------------------------------------------------------------
{skills if skills else "No skills specified."}

----------------------------------------------------------------------
PROJECTS & EXPERIENCE
----------------------------------------------------------------------
{experience if experience else "No project or experience data added."}

======================================================================
Generated via: Professional Resume Builder App (BCA Minor Project)
======================================================================
"""

    if name and email:
        # Modern Centered Download Button
        st.download_button(
            label="🚀 GENERATE & DOWNLOAD RESUME (.TXT)",
            data=resume_template,
            file_name=f"{name.replace(' ', '_')}_Resume.txt",
            mime="text/plain",
            use_container_width=True
        )
    else:
        st.warning("⚠️ Please enter your Name and Email ID to enable the Download feature.")
    st.markdown('</div>', unsafe_allow_html=True)
