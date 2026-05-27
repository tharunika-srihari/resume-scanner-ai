import os
from typing import List
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader
from pydantic import BaseModel, Field

# LiteLLM & LangGraph
import litellm
from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict

# Load environment variables
load_dotenv()

# Optional: Enable verbose logging if you want to see standard provider mapping inputs
litellm.set_verbose = False

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------------------------------
# 1. Define Object Validation Engine (Pydantic Schema)
# -------------------------------------------------------------------------
class ResumeAnalysis(BaseModel):
    extracted_skills: List[str] = Field(description="List of skills identified in the resume")
    ats_score: int = Field(description="ATS score from 0 to 100 based on job description alignment")
    matched_roles: List[str] = Field(description="Roles that closely match this candidate profile")
    missing_skills: List[str] = Field(description="Key keywords or technical competencies missing from the resume")
    improvement_suggestions: str = Field(description="Strategic feedback to optimize the resume structure")


# -------------------------------------------------------------------------
# 2. Define LangGraph State & Execution Blocks
# -------------------------------------------------------------------------
class AnalyzerState(TypedDict):
    resume_text: str
    job_description: str
    analysis_result: dict  # Using standard dictionary format for final unified storage


def run_ats_analysis(state: AnalyzerState):
    """Executes the analysis using LiteLLM structured completion."""
    
    # 🎯 SWAP MODELS EASILY RIGHT HERE:
    # Gemini -> "gemini/gemini-2.5-flash"
    # OpenAI -> "openai/gpt-4o-mini"
    # Anthropic -> "anthropic/claude-3-5-sonnet-20241022"
    selected_model = "gemini/gemini-2.5-flash"
    
    prompt = f"""
    You are an expert ATS (Applicant Tracking System). Analyze the following resume text against the provided job description.
    
    Resume Text:
    {state['resume_text']}
    
    Job Description:
    {state['job_description']}
    """
    
    # LiteLLM forces structural JSON format alignment directly via response_format
    response = litellm.completion(
        model=selected_model,
        messages=[{"role": "user", "content": prompt}],
        response_format=ResumeAnalysis,
        temperature=0.0
    )
    
    # Extract structural content handled directly by LiteLLM output parser
    raw_content = response.choices[0].message.content
    
    # LiteLLM handles serialization safely inside message object boundaries
    import json
    parsed_json = json.loads(raw_content)
    
    return {"analysis_result": parsed_json}


# -------------------------------------------------------------------------
# 3. Compile the LangGraph Lifecycle Application
# -------------------------------------------------------------------------
builder = StateGraph(AnalyzerState)

builder.add_node("analyze_node", run_ats_analysis)
builder.add_edge(START, "analyze_node")
builder.add_edge("analyze_node", END)

graph = builder.compile()


# -------------------------------------------------------------------------
# 4. Input Stream Cleanups & Fast API Endpoints
# -------------------------------------------------------------------------
def extract_text_from_pdf(file_file) -> str:
    reader = PdfReader(file_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

@app.post("/analyze")
async def analyze_resume(file: UploadFile = File(...), job_description: str = Form(...)):
    resume_text = extract_text_from_pdf(file.file)
    
    initial_input = {
        "resume_text": resume_text,
        "job_description": job_description
    }
    
    try:
        # Run graph workflow application mapping 
        final_state = graph.invoke(initial_input)
        return final_state["analysis_result"]
        
    except Exception as e:
        return {"error": "Execution lifecycle failure", "details": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)