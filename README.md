# 👁️ Vision AI Resume Screening Agent

---

### 🌐 **LIVE DEPLOYMENT**
**This application is live and ready to use!** **[Click here to access the Vision AI Resume Screener on Streamlit Cloud](https://vision-ai-resume-screener-080426.streamlit.app/)** *(Anyone can use this public link by entering their own Gemini API key in the sidebar).*

---

An intelligent, bias-reduced Applicant Tracking System (ATS) that evaluates candidate resumes against job descriptions using Multimodal AI (Google Gemini Vision). 

Unlike traditional ATS parsers that rely on fragile text extraction and fail on complex layouts or images, this agent "reads" resumes visually. It processes PDFs, screenshots, and image-based resumes to extract structured data, calculate an alignment score, and generate targeted interview questions.

## 🚀 Features: What It Can Do
* **Multimodal Document Parsing:** Reads standard text-based PDFs as well as image-based resumes (PNG, JPG) and scanned documents using Vision OCR.
* **Intelligent Scoring Matrix:** Evaluates candidates on a scale of 0-100 based strictly on skills, experience, and job description alignment to reduce unconscious bias.
* **Structured Data Extraction:** Automatically identifies and lists the candidate's total years of experience and core technical/soft skills.
* **Custom Interview Planner:** Analyzes "claims" and "gaps" in the candidate's profile to generate specific STAR (Situation, Task, Action, Result) interview questions for the recruiter.
* **Modern UI:** Built with a sleek, responsive Streamlit dashboard featuring tabs, progress bars, and expandable metrics.

## ⚠️ Limitations: What It Cannot Do
* **Final Hiring Decisions:** This tool is designed to *assist* recruiters, not replace them. It provides an initial screening signal, but human review is always required.
* **Word Document Support:** Currently, the application only accepts `.pdf`, `.png`, `.jpg`, and `.jpeg` formats. `.docx` files must be exported to PDF before uploading.
* **Data Persistence:** For privacy and security, the application does not store, save, or database any uploaded resumes or job descriptions after the browser session is closed. 
* **Bulk Processing:** The current UI is optimized for deep-diving into single candidate profiles one at a time, rather than batch-processing hundreds of files simultaneously.

## 🛠️ Technology Stack
* **Frontend:** [Streamlit](https://streamlit.io/) (for the interactive web dashboard)
* **AI/LLM:** [Google Gemini 2.5 Flash](https://aistudio.google.com/) (for multimodal reasoning, OCR, and fast generation)
* **Orchestration:** [LangChain](https://www.langchain.com/) (for prompt engineering and message formatting)
* **Data Structuring:** [Pydantic](https://docs.pydantic.dev/) (for forcing the LLM to output predictable JSON)
* **Document Processing:** [PyMuPDF / fitz](https://pymupdf.readthedocs.io/) (for rendering PDF pages into high-quality images)

---

## 💻 Installation & Setup

### Prerequisites
* Python 3.9 or higher installed on your machine.
* A free Google Gemini API Key. You can get one from [Google AI Studio](https://aistudio.google.com/app/apikey).

### 1. Clone the Repository
```bash
git clone https://github.com/prof-Anurag/Vision-AI-Resume-Screener.git
cd Vision-AI-Resume-Screener