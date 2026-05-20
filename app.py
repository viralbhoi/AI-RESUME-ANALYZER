import os
import io
import base64
from dotenv import load_dotenv
from PIL import Image
import pdf2image
import streamlit as st
import google.generativeai as genai

# -------------------- CONFIG & SETUP --------------------
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    st.error("Please set GOOGLE_API_KEY in your environment variables.")
    st.stop()

genai.configure(api_key=GOOGLE_API_KEY)

# -------------------- HELPER FUNCTIONS --------------------
def input_pdf_setup(uploaded_file) -> list:
    """
    Converts PDF pages to base64 images for Gemini's multimodal vision.
    This allows the AI to see formatting, layout, and text simultaneously.
    """
    if uploaded_file is None:
        raise FileNotFoundError("No file uploaded")
    
    try:
        pdf_bytes = uploaded_file.read()
        # You may need poppler installed on your system for pdf2image to work
        images = pdf2image.convert_from_bytes(pdf_bytes)
    except Exception as e:
        raise RuntimeError(f"PDF processing error: {e}. Ensure 'poppler' is installed.")

    parts = []
    for page in images:
        buf = io.BytesIO()
        page.save(buf, format="JPEG")
        parts.append({
            "mime_type": "image/jpeg",
            "data": base64.b64encode(buf.getvalue()).decode()
        })
    return parts

def generate_comprehensive_analysis(pdf_parts, metadata):
    """
    Constructs a highly detailed prompt based on user metadata and queries Gemini 2.5 Pro.
    """
    model = genai.GenerativeModel("gemini-2.5-flash")
    
    prompt = f"""
    You are an elite Executive Recruiter and ATS (Applicant Tracking System) Expert.
    Analyze the attached resume based on the following candidate profile:
    
    --- CANDIDATE METADATA ---
    - Current Status: {metadata['profile_type']}
    - Field of Study / Domain: {metadata['domain']}
    - Primary Target / Goal: {metadata['target']}
    """
    
    if metadata['profile_type'] == "Working Professional":
        prompt += f"""
    - Industry: {metadata['industry']}
    - Years of Experience: {metadata['experience']} years
    """
        
    prompt += """
    --- REQUIRED ANALYSIS ---
    Please provide a comprehensive, brutally honest, yet constructive analysis formatted in clean Markdown. Include the following sections:

    1. **Target Alignment Score:** Give a score from 0-100 on how well this resume fits their "Primary Target". Provide a 2-sentence justification.
    2. **First Impression & Layout:** Critique the visual hierarchy, readability, and ATS-friendliness of the format.
    3. **Strengths:** 3-4 bullet points highlighting their best assets for their target goal.
    4. **Critical Weaknesses & Skill Gaps:** What is missing? What might cause a recruiter to reject them for their target role?
    5. **Bullet Point Teardown:** Select 2 weak bullet points from their experience or projects. Show the "Original" and provide a "Rewritten" version using the STAR method (Situation, Task, Action, Result) with quantifiable metrics.
    6. **Project / Portfolio Strategy:** Analyze their current projects. Suggest 2 specific, high-impact projects they should build NEXT to bridge the gap between their current profile and their target goal.
    
    Format the output beautifully with headings, bold text, and bullet points. Do not use LaTeX.
    """
    
    try:
        response = model.generate_content([prompt, *pdf_parts])
        return response.text
    except Exception as e:
        return f"Error generating analysis: {e}"


# -------------------- STREAMLIT UI --------------------
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

st.title("🚀 Comprehensive GenAI Resume Analyzer")
st.markdown("Tailored feedback based on your specific career goals and current profile.")

# --- SIDEBAR: METADATA COLLECTION ---
with st.sidebar:
    st.header("👤 Candidate Profile")
    
    profile_type = st.radio("Current Status:", ["Student / New Grad", "Working Professional"])
    
    domain = st.text_input("Field of Study / Target Domain", placeholder="e.g., Computer Science, Marketing, Finance")
    
    if profile_type == "Working Professional":
        industry = st.text_input("Current Industry", placeholder="e.g., FinTech, E-commerce, Healthcare")
        experience = st.number_input("Years of Experience", min_value=1, max_value=40, value=2)
    else:
        industry = "Academia / N/A"
        experience = "0-1"
        
    st.markdown("---")
    st.header("🎯 Career Goal")
    target_options = [
        "Landing an Internship",
        "First Full-Time Job",
        "Job Switch (Same Industry)",
        "Career Transition (New Industry)",
        "Promotion / Senior Role"
    ]
    target = st.selectbox("What is your primary goal?", target_options)
    
    st.markdown("---")
    analyze_button_sidebar = st.button("Analyze Resume", type="primary", use_container_width=True)

# --- MAIN AREA: UPLOAD & RESULTS ---
uploaded_file = st.file_uploader("Upload your resume (PDF format)", type=["pdf"])

if uploaded_file:
    # Preview the PDF details
    st.success(f"📄 {uploaded_file.name} uploaded successfully.")

# Trigger Analysis
if analyze_button_sidebar:
    if not uploaded_file:
        st.error("⚠️ Please upload a resume PDF first before clicking Analyze.")
    elif not domain:
        st.warning("⚠️ Please fill in your 'Field of Study / Target Domain' in the sidebar.")
    else:
        with st.status("🧠 AI is analyzing your resume against your career goals...", expanded=True) as status:
            st.write("Converting PDF to vision format...")
            pdf_parts = input_pdf_setup(uploaded_file)
            
            metadata = {
                "profile_type": profile_type,
                "domain": domain,
                "industry": industry,
                "experience": experience,
                "target": target
            }
            
            st.write("Consulting GenAI Career Coach...")
            analysis_result = generate_comprehensive_analysis(pdf_parts, metadata)
            
            status.update(label="Analysis Complete!", state="complete", expanded=False)
            
        st.markdown("---")
        st.subheader("📊 Your Personalized Resume Report")
        
        # Display the result inside a nice container
        with st.container(border=True):
            st.markdown(analysis_result)