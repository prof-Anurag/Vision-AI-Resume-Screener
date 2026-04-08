import streamlit as st
import os
import fitz 
import base64
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

os.environ["PYTHONUTF8"] = "1"
os.environ["PYTHONIOENCODING"] = "utf-8"

# ==========================================
# 1. DEFINE THE DATA STRUCTURE (PYDANTIC)
# ==========================================
class CandidateEvaluation(BaseModel):
    extracted_skills: list[str] = Field(description="List of technical and soft skills found in the resume.")
    years_experience: int = Field(description="Total estimated years of professional experience.")
    match_score: int = Field(description="Score from 0 to 100 indicating how well the resume matches the job description.")
    justification: str = Field(description="A 3-sentence explanation justifying the match score.")
    interview_questions: list[str] = Field(description="3 targeted interview questions tailored to the candidate's specific background and claims.")

# ==========================================
# 2. THE MULTIMODAL EXTRACTION LOGIC
# ==========================================
def convert_file_to_base64_images(uploaded_file):
    """Takes a PDF or Image, and converts its pages into base64 encoded images for Gemini."""
    base64_images = []
    
    try:
        file_bytes = uploaded_file.read()
        
        # If it's a PDF, render each page as an image
        if uploaded_file.name.lower().endswith('.pdf'):
            doc = fitz.open(stream=file_bytes, filetype="pdf")
            for page in doc:
                # Render page to an image (pixmap)
                pix = page.get_pixmap(dpi=150) # 150 DPI is a good balance of quality and speed
                img_bytes = pix.tobytes("png")
                b64_string = base64.b64encode(img_bytes).decode("utf-8")
                base64_images.append(b64_string)
        
        # If it's already an image, just convert it directly
        elif uploaded_file.name.lower().endswith(('.png', '.jpg', '.jpeg')):
            b64_string = base64.b64encode(file_bytes).decode("utf-8")
            base64_images.append(b64_string)
            
    except Exception as e:
        st.error(f"Failed to process file: {e}")
        
    return base64_images

def evaluate_candidate_vision(base64_images, job_description, api_key):
    """Sends the images and JD to Gemini Vision for structured evaluation."""
    os.environ["GOOGLE_API_KEY"] = api_key
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.1)
    structured_llm = llm.with_structured_output(CandidateEvaluation)
    
    # 1. Define the text instructions
    text_prompt = f"""
    You are an expert technical recruiter. Analyze the provided images of a candidate's resume against the job description below.
    Extract the text visually from the images. Focus strictly on skills, experience, and qualifications to minimize bias.
    
    Job Description:
    {job_description}
    """
    
    # 2. Build the Multimodal Message payload
    message_content = [{"type": "text", "text": text_prompt}]
    
    # Append every page of the resume as an image
    for b64_img in base64_images:
        message_content.append({
            "type": "image_url",
            "image_url": {"url": f"data:image/png;base64,{b64_img}"}
        })
        
    # 3. Create the final HumanMessage and invoke the model
    message = HumanMessage(content=message_content)
    return structured_llm.invoke([message])


# ==========================================
# 3. MODERN STREAMLIT USER INTERFACE
# ==========================================
st.set_page_config(page_title="AI Resume Screener", page_icon="👁️", layout="wide", initial_sidebar_state="expanded")

# Custom CSS for a cleaner look (hides Streamlit default header/footer)
st.markdown("""
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        .block-container {padding-top: 2rem;}
    </style>
""", unsafe_allow_html=True)

st.title("👁️ Vision AI Resume Screener")
st.markdown("Automated, unbiased candidate evaluation using multimodal OCR.")

with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("Enter Gemini API Key", type="password", help="Your key is secure and never stored.")
    st.markdown("[Get your free API key here](https://aistudio.google.com/app/apikey)")
    st.markdown("---")
    st.caption("Powered by Google Gemini 2.5 Flash")

# Create sleek tabs for workflow
tab1, tab2 = st.tabs(["📤 Setup & Upload", "📊 Candidate Dashboard"])

with tab1:
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.subheader("1. Job Requirements")
        job_desc = st.text_area("Paste the Job Description here:", height=300, placeholder="E.g., We are looking for a Senior Python Developer with AWS experience...")

    with col2:
        st.subheader("2. Candidate Resume")
        st.info("Upload a PDF, or a screenshot (PNG/JPG) of the resume.")
        uploaded_file = st.file_uploader("Drop file here", type=["pdf", "png", "jpg", "jpeg"], label_visibility="collapsed")
        
    st.markdown("<br>", unsafe_allow_html=True)
    analyze_button = st.button("🚀 Analyze Candidate", type="primary", use_container_width=True)

# Execution Logic
if analyze_button:
    if not api_key:
        st.toast("⚠️ Please enter your API Key in the sidebar.", icon="🔑")
    elif not job_desc:
        st.toast("⚠️ Please paste a Job Description.", icon="📝")
    elif not uploaded_file:
        st.toast("⚠️ Please upload a resume.", icon="📄")
    else:
        with st.spinner("Activating Vision AI. Scanning document and analyzing profile..."):
            try:
                base64_images = convert_file_to_base64_images(uploaded_file)
                
                if not base64_images:
                    st.error("🚨 Error: Could not convert the file into readable images.")
                else:
                    evaluation = evaluate_candidate_vision(base64_images, job_desc, api_key)
                    
                    st.toast("Analysis Complete!", icon="✅")
                    
                    # --- RENDER RESULTS IN TAB 2 ---
                    with tab2:
                        st.header("Candidate Evaluation Matrix")
                        st.markdown("---")
                        
                        # Top Row: High-level metrics
                        m1, m2, m3 = st.columns([1, 1, 2])
                        with m1:
                            st.metric(label="Match Score", value=f"{evaluation.match_score} / 100")
                        with m2:
                            st.metric(label="Estimated Experience", value=f"{evaluation.years_experience} Yrs")
                        with m3:
                            st.markdown("**Alignment Progress**")
                            st.progress(evaluation.match_score / 100)
                            
                        st.markdown("<br>", unsafe_allow_html=True)
                        
                        # Middle Row: Justification and Skills
                        c1, c2 = st.columns([2, 1], gap="large")
                        with c1:
                            st.subheader("🧠 AI Justification")
                            st.info(evaluation.justification)
                        with c2:
                            st.subheader("🛠️ Extracted Skills")
                            # Use nice pill-shaped boxes for skills if possible, or a clean list
                            for skill in evaluation.extracted_skills:
                                st.markdown(f"- `{skill}`")
                        
                        st.markdown("<br>", unsafe_allow_html=True)
                        
                        # Bottom Row: Expandable Interview Questions
                        st.subheader("🎯 Custom Interview Plan")
                        st.markdown("Targeted questions generated based on gaps or claims in the candidate's profile.")
                        
                        for i, q in enumerate(evaluation.interview_questions, 1):
                            with st.expander(f"Question {i}"):
                                st.write(q)
                                st.caption("Listen for specific STAR (Situation, Task, Action, Result) responses.")
                                
            except Exception as e:
                st.error(f"An error occurred: {e}")