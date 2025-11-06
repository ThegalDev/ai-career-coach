#  AI Career Coach

**Your Personal Job Application Assistant - Powered by Gemini AI**
[![GitHub stars](https://img.shields.io/github/stars/ThegalDev/ai-career-coach?style=social)](https://github.com/ThegalDev/ai-career-coach/stargazers)
Stop spending hours tweaking resumes and writing cover letters. Let AI do the heavy lifting while you focus on landing that dream job.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![Google Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![Free](https://img.shields.io/badge/Cost-FREE-brightgreen)

##  What This Does

This is a full-stack web application that uses Google's Gemini AI to help you:

1. **Transform your resume** - Upload your CV, specify the role you're targeting, and get an ATS-optimized, keyword-rich resume that actually gets past the bots
2. **Generate cover letters** - Stop staring at blank pages. Get personalized, compelling cover letters that hiring managers actually want to read
3. **Get honest career advice** - Real talk about your gaps, strengths, and what you need to do to be competitive
4. **Track your applications** - Auto-log everything to Google Sheets so you never lose track of where you applied

No BS. No fluff. Just clean, professional output that works.


## Features

### Resume Enhancer
- Upload PDF or paste text
- Target specific positions
- Add custom instructions
- Get ATS-optimized output with quantified achievements
- Clean formatting (no weird markdown or asterisks)

### Cover Letter Generator
- Personalized to each company and role
- Matches your experience to job requirements
- Professional yet conversational tone
- Auto-logs to your job tracker

### Career Advisor
- Honest gap analysis
- Actionable improvement plans
- Application strategy tailored to your background
- Interview prep guidance
- Reality check on your candidacy strength

### Job Tracker
- Auto-logs every cover letter you generate
- Manual entry for other applications
- Track status (Applied, Interview, Offer, Rejected)
- View recent applications at a glance
- Syncs with Google Sheets

---

##  Tech Stack

**Frontend:**
- HTML, CSS, JavaScript
- Modern, clean UI with smooth animations
- Mobile responsive

**Backend:**
- Python Flask
- Google Gemini AI (gemini-2.0-flash-exp)
- Google Sheets API for tracking
- PyPDF2 for resume parsing

**Infrastructure:**
- Local development server
- File upload handling
- CORS enabled
- Error handling and validation

---

##  Installation

### Prerequisites
- Python 3.8+
- Google Gemini API key
- Google Sheets API credentials (optional, for job tracking)

### Step 1: Clone & Setup

```bash
# Clone or download this repo
cd ai-career-coach

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install flask flask-cors google-generativeai gspread oauth2client PyPDF2 python-dotenv
```

### Step 2: Get Your API Keys

**Gemini API Key:**
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy it

**Google Sheets (Optional but Recommended):**
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable Google Sheets API
4. Create a service account
5. Download the JSON credentials file
6. Rename it to `credentials.json` and put it in your project root
7. Create a Google Sheet and share it with the service account email (found in credentials.json)
8. Copy the Sheet ID from the URL

### Step 3: Configure Environment

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GOOGLE_SHEET_ID=your_google_sheet_id_here
```

### Step 4: Project Structure

Make sure your folders look like this:

```
ai-career-coach/
├── app.py
├── .env
├── credentials.json (optional)
├── requirements.txt
├── utils/
│   ├── __init__.py
│   ├── gemini_helper.py
│   ├── sheets_helper.py
│   └── pdf_helper.py
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
└── temp_uploads/ (auto-created)
```

### Step 5: Run It

```bash
python app.py
```

Open your browser and go to: **http://127.0.0.1:5000**

---

##  How to Use

### Resume Enhancement
1. Enter your target position (e.g., "AI Engineer", "Data Scientist")
2. Upload your resume (PDF/TXT) or paste the text
3. Add custom instructions if you want (optional)
4. Click "Enhance My Resume"
5. Copy the output and use it

**Pro Tip:** Be specific with your target position. "Senior Python Developer at FinTech Company" works better than just "Developer"

### Cover Letter Generation
1. Fill in your name, company, and position
2. Paste the full job description
3. Upload your resume
4. Click "Generate Cover Letter"
5. It auto-logs to your tracker

**Pro Tip:** Include the full job posting, not just requirements. Context matters.

### Career Advice
1. Enter target position
2. Paste job requirements
3. Upload your resume
4. Get honest feedback on your gaps and strengths
5. Follow the action plan

**Pro Tip:** Don't take it personally. The AI is brutally honest because that's what helps you improve.

### Job Tracking
1. Applications from cover letters are auto-logged
2. Manually add others through the tracker tab
3. Update status as you progress
4. Click refresh to see latest entries


##  Configuration

### Gemini Settings (in `gemini_helper.py`)

```python
self.generation_config = {
    'temperature': 0.7,      # Creativity (0.0-1.0)
    'top_p': 0.95,           # Diversity
    'top_k': 64,             # Token sampling
    'max_output_tokens': 8192  # Response length
}
```

### Safety Settings

Currently set to `BLOCK_NONE` for all categories because this is for personal use. If you're deploying publicly, you might want to reconsider this.

---

## Troubleshooting

**"GEMINI_API_KEY not found"**
- Check your `.env` file exists
- Make sure there are no quotes around the API key
- Restart the server after adding the key

**"Could not connect to Google Sheets"**
- Check `credentials.json` is in the root folder
- Verify you shared the sheet with the service account email
- Make sure `GOOGLE_SHEET_ID` is in your `.env` file
- Job tracker will work without it, just won't sync

**"File too large"**
- Max file size is 5MB
- Convert large PDFs to text first or compress them

**"Could not extract text from PDF"**
- Your PDF might be image-based
- Use an OCR tool first or paste the text manually

**Resume output has weird formatting**
- Make sure you're using the updated `gemini_helper.py`
- The cleaning functions remove markdown and asterisks
- If issues persist, adjust the prompt template

---

##  Known Issues & Future Improvements

**Current Limitations:**
- Only supports PDF and TXT files (no DOCX yet)
- Google Sheets sync is one-way (no editing from sheets)
- No user authentication (single-user app)
- File uploads are temporary (deleted after processing)

**Coming Soon (Maybe):**
- DOCX support
- LinkedIn integration
- Email draft generation
- Interview question generator
- Salary negotiation coach
- Multi-user support with authentication

---

##  Security Notes

**Important:**
- This is designed for **personal use only**
- Never commit your `.env` file or `credentials.json` to GitHub
- Add them to `.gitignore` immediately
- Your API keys have spending limits - monitor usage
- Don't share your credentials with anyone

**Add to `.gitignore`:**
```
.env
credentials.json
temp_uploads/
__pycache__/
*.pyc
venv/
```

---

##  Tips for Best Results

1. **Be specific about the role** - "Senior Backend Engineer specializing in microservices" beats "Developer"
2. **Include the full job description** - More context = better output
3. **Quantify everything in your resume** - AI needs numbers to work with
4. **Review and personalize** - Don't just copy-paste. Add your voice.
5. **Update your portfolio** - The AI will mention it, make sure it's current
6. **Use the career advisor** - Honest feedback helps you improve faster

---

##  License

This is for personal use. Do whatever you want with it. No warranty, no liability. Use at your own risk.

---

##  Questions?

This was built to solve a real problem: job applications suck and take forever. If you're using this, you get it.

If something breaks, check the troubleshooting section first. If you find bugs or have ideas, feel free to contribute.

**Built with ❤️ for job seekers everywhere who are tired of spending 3 hours on one application.**

---

## 🎓 Credits

- **Gemini AI** by Google - The brain behind the operation
- **Flask** - Simple, clean, gets the job done
- **Google Sheets API** - Free database FTW
- **You** - For actually reading this README instead of just diving in and breaking things

Now go land that job. 