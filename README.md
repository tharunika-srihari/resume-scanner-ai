# AI Resume Analyzer

An intelligent resume analysis tool that uses Google's Generative AI (Gemini) to evaluate your resume against job descriptions. Get instant feedback on your ATS score, matched skills, missing skills, and personalized improvement suggestions.

## Features

✨ **AI-Powered Analysis**
- Leverages Google Generative AI (Gemini 2.5) for intelligent resume matching
- Extracts relevant skills from your resume
- Calculates ATS (Applicant Tracking System) compatibility score

📊 **Comprehensive Feedback**
- **ATS Match Score**: Get a percentage score indicating how well your resume matches the job description
- **Extracted Skills**: See all technical and professional skills identified in your resume
- **Missing Skills**: Identify key skills required by the job that aren't in your resume
- **Potential Roles**: Discover what job roles your resume qualifies for
- **Improvement Suggestions**: Receive actionable advice to strengthen your resume

🎨 **Modern UI**
- Clean, minimalist interface
- Real-time analysis
- Professional styling with visual feedback

## Project Structure

```
airesume_proj/
├── backend/
│   ├── main.py              # FastAPI server with resume analysis endpoint
│   └── main1.py             # Alternative backend implementation
├── frontend/
│   ├── index.html           # Resume analyzer UI
│   └── app.js               # Frontend logic for API communication
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Prerequisites

- **Python 3.8+**
- **Google Generative AI API Key** (free tier available at [Google AI Studio](https://aistudio.google.com/))
- **Modern web browser** (Chrome, Firefox, Safari, Edge)

## Installation

### 1. Clone or navigate to the project directory
```bash
cd airesume_proj
```

### 2. Create and activate a Python virtual environment
```bash
# Create virtual environment
python -m venv airesume

# Activate virtual environment
# On Windows:
airesume\Scripts\activate
# On macOS/Linux:
source airesume/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the project root:
```bash
GEMINI_API_KEY=your_google_api_key_here
```

Replace `your_google_api_key_here` with your actual Google Gemini API key.

## Usage

### Start the Backend Server

```bash
cd backend
python main.py
```

The FastAPI server will start at `http://127.0.0.1:8000`

### Open the Frontend

1. Open `frontend/index.html` in your web browser, or
2. Use a local server:
   ```bash
   # Using Python
   python -m http.server 8001 --directory frontend
   
   # Using Node.js (if installed)
   npx http-server frontend
   ```

3. Navigate to `http://localhost:8001` (or the port shown)

### Analyze Your Resume

1. **Upload Resume**: Click the file input and select your resume (PDF format)
2. **Paste Job Description**: Paste the complete job posting in the text area
3. **Click "Analyze Match"**: Wait for the AI to process your documents
4. **Review Results**: See your ATS score, skills analysis, and suggestions

## API Endpoints

### `POST /analyze`

Analyzes a resume against a job description.

**Request:**
- `file` (multipart/form-data): PDF resume file
- `job_description` (form data): Text of the job description

**Response:**
```json
{
  "extracted_skills": ["Python", "FastAPI", "Machine Learning"],
  "ats_score": 85,
  "matched_roles": ["Senior Software Engineer", "ML Engineer"],
  "missing_skills": ["Kubernetes", "Docker"],
  "improvement_suggestions": "Consider adding experience with containerization..."
}
```

## Technologies Used

### Backend
- **FastAPI**: Modern web framework for building APIs
- **Google Generative AI**: AI-powered resume analysis
- **PyPDF**: PDF text extraction
- **Python-dotenv**: Environment variable management

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with CSS variables
- **Vanilla JavaScript**: No dependencies, lightweight interaction

## Environment Setup

### Required Environment Variables
- `GEMINI_API_KEY`: Your Google Generative AI API key

### Get Your API Key

1. Visit [Google AI Studio](https://aistudio.google.com/)
2. Click "Create API Key"
3. Copy the generated key to your `.env` file

## Troubleshooting

### "Could not connect to the backend python server"
- Ensure the FastAPI server is running on `http://127.0.0.1:8000`
- Check that no firewall is blocking the connection
- Verify the backend process hasn't crashed

### "Failed to parse AI response"
- Check your GEMINI_API_KEY in the `.env` file
- Ensure you have API quota remaining
- Try with a simpler job description

### PDF Upload Issues
- Ensure the file is a valid PDF format
- Check that the PDF isn't password-protected
- Try with a different PDF file

## Dependencies

Key packages (see `requirements.txt` for full list):
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `google-generativeai` - AI API client
- `pypdf` - PDF text extraction
- `python-dotenv` - Environment variable management
- `aiohttp` - Async HTTP client
- `pydantic` - Data validation

## Future Enhancements

- [ ] Support for multiple file formats (DOCX, TXT)
- [ ] Job posting crawling and suggestions
- [ ] Resume template optimization
- [ ] Historical analysis tracking
- [ ] Bulk resume analysis
- [ ] Interview preparation tips

## Contributing

Feel free to fork, modify, and submit pull requests for improvements.

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review the backend server logs for error details
3. Check browser console (F12) for frontend errors

---

**Happy Resume Optimizing! 🚀**
