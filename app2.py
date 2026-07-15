import streamlit as st
import os

# Page Configurations (Latest Modern Theme)
st.set_page_config(
    page_title="AI-Powered Resume Builder",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom Styling for Premium Look
st.markdown("""
    <style>
    .main { background-color: #0f172a; color: #f8fafc; }
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        background-color: #1e293b !important;
        color: #f8fafc !important;
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
    }
    .header-style {
        text-align: center;
        color: #38bdf8;
        padding: 20px;
        background: #1e293b;
        border-radius: 12px;
        margin-bottom: 25px;
        border-left: 5px solid #0ea5e9;
    }
    .footer-style {
        text-align: center;
        padding: 15px;
        background: #1e293b;
        color: #94a3b8;
        font-size: 13px;
        border-radius: 8px;
        margin-top: 50px;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER SECTION
# ==========================================
st.markdown("""
    <div class="header-style">
        <h1 style='margin:0;'>PRO-LEVEL RESUME BUILDER</h1>
        <p style='margin:5px 0 0 0; color:#94a3b8;'>BCA Semester-V Minor Project Workspace</p>
    </div>
""", unsafe_allow_html=True)

# Main Application Layout split into 2 Columns (Khali space bharne ke liye)
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("👤 Personal Details")
    name = st.text_input("Full Name *", placeholder="e.g. Meraj Ansari")
    email = st.text_input("Email ID *", placeholder="name@example.com")
    phone = st.text_input("Phone Number", placeholder="e.g. 9889512879")
    
    st.subheader("🎓 Academic Background")
    education = st.text_area("Education Details", placeholder="e.g. Bachelor of Computer Applications\nKhwaja Moinuddin Chishti Language University", height=100)

with col2:
    st.subheader("⚡ Technical Skillset")
    skills = st.text_area("Core Skills", placeholder="e.g. Python, Full-Stack Web Development, Data Structures", height=100)
    
    st.subheader("💼 Projects & Experience")
    experience = st.text_area("Work / Major & Minor Projects", placeholder="e.g. Developed an Automated Resume Builder App using Python...", height=150)

st.markdown("---")

# Backend Logic & File Download Button
if name and email:
    # Creating dynamic formatted layout
    resume_template = f"""======================================================================
                              RESUME
======================================================================

CONTACT DETAILS
----------------------------------------------------------------------
Full Name : {name}
Email ID  : {email}
Phone No  : {phone}

EDUCATION BACKGROUND
----------------------------------------------------------------------
{education}

CORE TECHNICAL SKILLS
----------------------------------------------------------------------
{skills}

PROJECTS & WORK EXPERIENCE
----------------------------------------------------------------------
{experience}

======================================================================
Generated via: Professional Resume Builder App (BCA Minor Project)
======================================================================
"""
    
    # Modern Download Button centered
    st.download_button(
        label="🚀 GENERATE & DOWNLOAD RESUME (.TXT)",
        data=resume_template,
        file_name=f"{name.replace(' ', '_')}_Resume.txt",
        mime="text/plain",
        use_container_width=True
    )
else:
    st.warning("⚠️ Please enter your Name and Email ID to unlock the download option.")

# ==========================================
# FOOTER SECTION
# ==========================================
st.markdown("""
    <div class="footer-style">
        Developed by <b>Meraj</b> | BCA V-Sem Minor Project Prototype | © 2026 All Rights Reserved
    </div>
""", unsafe_allow_html=True)