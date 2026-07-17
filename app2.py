import streamlit as st
from fpdf import FPDF
import base64

# Page Title & Config
st.set_page_config(
    page_title="Pro-Level Resume Builder",
    page_icon="💼",
    layout="wide"
)

# Custom Premium CSS to fix the input text visibility issue in both light and dark modes
custom_css = """
<style>
    /* Styling Main Title Header */
    .main-header {
        background: linear-gradient(135deg, #0f172a, #1e293b);
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        color: #f8fafc;
        margin-bottom: 30px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
        border: 1px solid #334155;
    }
    .main-header h1 {
        color: #38bdf8 !important;
        font-weight: 800;
        margin-bottom: 5px;
        font-family: 'Segoe UI', system-ui, sans-serif;
    }
    .main-header p {
        color: #94a3b8;
        font-size: 1.1rem;
    }

    /* Core Input Box CSS overrides to guarantee maximum text readability */
    div[data-baseweb="input"] input, div[data-baseweb="textarea"] textarea {
        color: #1e293b !important; /* Forces dark slate color for typed text */
        background-color: #f8fafc !important; /* Beautiful off-white background */
        font-weight: 500 !important;
        border-radius: 8px !important;
    }

    /* Input placeholders */
    div[data-baseweb="input"] input::placeholder, div[data-baseweb="textarea"] textarea::placeholder {
        color: #64748b !important;
    }

    /* Custom Cards for UI layout */
    .section-card {
        background-color: rgba(30, 41, 59, 0.4);
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #38bdf8;
        margin-bottom: 20px;
        border-right: 1px solid rgba(255,255,255,0.05);
        border-top: 1px solid rgba(255,255,255,0.05);
        border-bottom: 1px solid rgba(255,255,255,0.05);
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# Main Banner Layout
st.markdown(
    """
    <div class="main-header">
        <h1>PRO-LEVEL RESUME BUILDER</h1>
        <p>BCA Semester-V Minor Project Workspace  •  Dynamic PDF Engine Edition</p>
    </div>
    """, 
    unsafe_allow_html=True
)

# Sidebar Design for Photo Upload and Theme Preview
with st.sidebar:
    st.markdown("### 🛠️ App Workspace Settings")
    st.info("Input text visibility and dynamic white contrast patches have been fixed permanently for both Light and Dark systems!")
    
    st.markdown("---")
    st.markdown("### 📸 Profile Image")
    uploaded_photo = st.file_uploader("Upload your photo (Optional for PDF)", type=["jpg", "png", "jpeg"])
    
    if uploaded_photo:
        st.success("Photo received successfully!")
        st.image(uploaded_photo, caption="Uploaded Profile Photo", width=120)

# Layout Setup using columns
col1, col2 = st.columns([1.1, 0.9])

with col1:
    st.markdown('<div class="section-card"><h3>👤 Personal Details</h3></div>', unsafe_allow_html=True)
    full_name = st.text_input("Full Name*", placeholder="e.g., Mohd Meraj Ansari")
    email = st.text_input("Email ID*", placeholder="e.g., mohdmerajansari489@gmail.com")
    phone = st.text_input("Phone Number", placeholder="e.g., +91 9889512879")
    address = st.text_input("Address / Location", placeholder="e.g., Lucknow, Uttar Pradesh")
    linkedin = st.text_input("LinkedIn / GitHub Profile", placeholder="e.g., linkedin.com/in/merajansari")

    st.markdown('<div class="section-card"><h3>🎓 Academic Background</h3></div>', unsafe_allow_html=True)
    college = st.text_input("College / University Name", placeholder="e.g., Khwaja Moinuddin Chishti Language University, Lucknow")
    degree = st.text_input("Degree & Stream", placeholder="e.g., Bachelor of Computer Applications (BCA)")
    grad_year = st.text_input("Graduation Year / Duration", placeholder="e.g., 2023 - 2026")
    grade = st.text_input("CGPA / Percentage", placeholder="e.g., 8.5 CGPA")

with col2:
    st.markdown('<div class="section-card"><h3>⚡ Technical Skillset</h3></div>', unsafe_allow_html=True)
    core_skills = st.text_area("Core Technical Skills", placeholder="e.g., Python Programming, Tkinter GUI, Streamlit Web Framework, SQLite Database, File Handling, Data Structures", height=105)
    soft_skills = st.text_input("Soft Skills", placeholder="e.g., Problem Solving, Team Leadership, Technical Presentation")

    st.markdown('<div class="section-card"><h3>💼 Projects & Experience</h3></div>', unsafe_allow_html=True)
    project_title = st.text_input("Major / Minor Project Title", placeholder="e.g., Password Strength Analyzer & Security Log System")
    project_desc = st.text_area("Project Description & Key Highlights", placeholder="Developed a secure desktop application using Tkinter and Python File Handling to analyze complexity and securely mask results.", height=115)

# FPDF Engine to generate Resume PDF dynamically
class ResumePDF(FPDF):
    def header(self):
        # Top margin / spacing
        pass
        
    def footer(self):
        # Footer page numbering
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def create_resume_pdf():
    pdf = ResumePDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Primary Theme Color (Teal Blue)
    primary_color = (15, 23, 42) # Hex: #0F172A
    accent_color = (14, 165, 233) # Hex: #0EA5E9
    text_color = (30, 41, 59) # Hex: #1E293B
    light_grey = (241, 245, 249) # Hex: #F1F5F9

    # Name and Title Header Band
    pdf.set_fill_color(*primary_color)
    pdf.rect(0, 0, 210, 45, 'F')
    
    pdf.set_y(10)
    pdf.set_font('Arial', 'B', 22)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(0, 10, full_name.upper() if full_name else "MOHD MERAJ ANSARI", ln=True, align='C')
    
    pdf.set_font('Arial', 'I', 11)
    pdf.set_text_color(*accent_color)
    pdf.cell(0, 6, "COMPUTER APPLICATIONS GRADUATE / BCA STUDENT", ln=True, align='C')
    
    # Personal info strip inside header
    pdf.set_y(32)
    pdf.set_font('Arial', '', 9)
    pdf.set_text_color(226, 232, 240)
    contact_info = f"Email: {email if email else 'N/A'}  |  Phone: {phone if phone else 'N/A'}  |  Location: {address if address else 'N/A'}"
    pdf.cell(0, 5, contact_info, ln=True, align='C')
    
    pdf.set_y(52)
    
    # ------------------ SECTIONS GENERATOR ------------------
    
    # Helper to print section titles with accent bars
    def print_section_heading(title):
        pdf.ln(4)
        pdf.set_font('Arial', 'B', 12)
        pdf.set_text_color(*primary_color)
        pdf.cell(0, 8, title, ln=True)
        # Line strip below heading
        current_y = pdf.get_y()
        pdf.set_draw_color(*accent_color)
        pdf.set_line_width(0.6)
        pdf.line(10, current_y, 200, current_y)
        pdf.ln(3)

    # 1. PROFESSIONAL SUMMARY
    print_section_heading("PROFESSIONAL SUMMARY")
    pdf.set_font('Arial', '', 10)
    pdf.set_text_color(*text_color)
    summary_text = (
        f"A motivated and detail-oriented Computer Applications student specializing in modern Python technologies. "
        f"Experienced in developing GUI tools like Tkinter, database concepts, and dynamic web deployments using Streamlit. "
        f"Possesses strong logical skills and hands-on exposure to implementing emerging software technologies."
    )
    pdf.multi_cell(0, 5.5, summary_text)
    
    # 2. EDUCATION
    print_section_heading("ACADEMIC BACKGROUND")
    pdf.set_font('Arial', 'B', 10.5)
    pdf.set_text_color(*primary_color)
    pdf.cell(140, 5.5, degree if degree else "Bachelor of Computer Applications (BCA)", ln=False)
    pdf.set_font('Arial', 'I', 10)
    pdf.set_text_color(100, 116, 139)
    pdf.cell(50, 5.5, grad_year if grad_year else "2023 - 2026", ln=True, align='R')
    
    pdf.set_font('Arial', '', 10)
    pdf.set_text_color(*text_color)
    pdf.cell(0, 5.5, college if college else "Khwaja Moinuddin Chishti Language University, Lucknow", ln=True)
    if grade:
        pdf.set_font('Arial', 'B', 9.5)
        pdf.set_text_color(*accent_color)
        pdf.cell(0, 5.5, f"Performance: {grade}", ln=True)
        
    # 3. PROJECTS & LAB WORK
    print_section_heading("KEY PROJECTS & EXPERIENCE")
    pdf.set_font('Arial', 'B', 10.5)
    pdf.set_text_color(*primary_color)
    pdf.cell(0, 5.5, project_title if project_title else "AI-Powered Resume Builder & Python System", ln=True)
    
    pdf.set_font('Arial', '', 10)
    pdf.set_text_color(*text_color)
    p_desc = project_desc if project_desc else "Built a premium, functional workspace using modern system integration to dynamically render reports and handle files securely."
    pdf.multi_cell(0, 5.5, p_desc)
    
    # 4. TECHNICAL SKILLS
    print_section_heading("TECHNICAL SKILLS")
    pdf.set_font('Arial', 'B', 10)
    pdf.set_text_color(*primary_color)
    pdf.cell(45, 6, "Core Technologies:", ln=False)
    pdf.set_font('Arial', '', 10)
    pdf.set_text_color(*text_color)
    skills_list = core_skills if core_skills else "Python, Streamlit, HTML5, CSS3, Tkinter GUI, File Handling"
    pdf.multi_cell(0, 6, skills_list)
    
    if soft_skills:
        pdf.ln(1)
        pdf.set_font('Arial', 'B', 10)
        pdf.set_text_color(*primary_color)
        pdf.cell(45, 6, "Soft Skills:", ln=False)
        pdf.set_font('Arial', '', 10)
        pdf.set_text_color(*text_color)
        pdf.multi_cell(0, 6, soft_skills)
        
    # 5. PERSONAL PORTFOLIO / INFO
    if linkedin or address:
        print_section_heading("ADDITIONAL INFORMATION")
        pdf.set_font('Arial', 'B', 10)
        pdf.set_text_color(*primary_color)
        
        if linkedin:
            pdf.cell(45, 6, "Online Profiles:", ln=False)
            pdf.set_font('Arial', '', 10)
            pdf.set_text_color(*accent_color)
            pdf.cell(0, 6, linkedin, ln=True)
            
        if address:
            pdf.set_font('Arial', 'B', 10)
            pdf.set_text_color(*primary_color)
            pdf.cell(45, 6, "Permanent Address:", ln=False)
            pdf.set_font('Arial', '', 10)
            pdf.set_text_color(*text_color)
            pdf.cell(0, 6, address, ln=True)

    # Output to virtual string buffer
    return pdf.output(dest='S').encode('latin1')

# Bottom Action Button for Generating Professional PDF
st.markdown("---")
if st.button("🔥 GENERATE PROFESSIONAL RESUME PDF", use_container_width=True):
    if not full_name or not email:
        st.error("Please fill in the mandatory fields (*): 'Full Name' and 'Email ID' to generate your PDF resume.")
    else:
        with st.spinner("Generating premium aligned PDF file..."):
            try:
                pdf_bytes = create_resume_pdf()
                
                # Base64 coding to embedded iframe for rendering dynamic preview
                base64_pdf = base64.b64encode(pdf_bytes).decode('utf-8')
                pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="600" type="application/pdf"></iframe>'
                
                st.success("🎉 Your professional PDF Resume is ready!")
                
                # PDF Download Button
                st.download_button(
                    label="📥 Download Resume PDF",
                    data=pdf_bytes,
                    file_name=f"Resume_{full_name.replace(' ', '_')}.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
                
                # Embed the PDF in a frame on page
                st.markdown("### 👀 Live Resume Preview")
                st.markdown(pdf_display, unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"Error during PDF compilation: {str(e)}")
