import os
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader
import google.generativeai as genai
import json
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔑 PUT YOUR ACTUAL SECRET KEY INSIDE THESE QUOTES:
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

def extract_text_from_pdf(file_file) -> str:
    reader = PdfReader(file_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

@app.post("/analyze")
async def analyze_resume(file: UploadFile = File(...), job_description: str = Form(...)):
    resume_text = extract_text_from_pdf(file.file)
    
    prompt = f"""
    You are an expert ATS (Applicant Tracking System). Analyze the following resume text against the provided job description.
    
    Resume Text:
    {resume_text}
    
    Job Description:
    {job_description}
    
    Provide the response strictly in valid JSON format with the following keys. Do not include any markdown formatting wrappers:
    {{
      "extracted_skills": ["list", "of", "skills"],
      "ats_score": 85, 
      "matched_roles": ["Role 1"],
      "missing_skills": ["skill1"],
      "improvement_suggestions": "Advice."
    }}
    """ 
    print("prompt1", prompt)
    
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(prompt)
    
    try:
        clean_text = response.text.strip()
        if clean_text.startswith("```json"):
            clean_text = clean_text[7:]
        if clean_text.endswith("```"):
            clean_text = clean_text[:-3]
        
        result_json = json.loads(clean_text.strip())
        return result_json
    except Exception as e:
        return {"error": "Failed to parse AI response", "raw_response": response.text}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)