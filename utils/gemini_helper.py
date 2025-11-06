"""
Gemini AI Helper Module - NO SAFETY RESTRICTIONS
For personal use only
"""

import google.generativeai as genai
from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv()

class GeminiHelper:
    """Helper class for interacting with Gemini AI"""
    
    def __init__(self):
        """Initialize Gemini with NO safety restrictions"""
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables!")
        
        genai.configure(api_key=api_key)
        
        # NO SAFETY SETTINGS - Personal use only!
        self.safety_settings = {
            "HARM_CATEGORY_HARASSMENT": "BLOCK_NONE",
            "HARM_CATEGORY_HATE_SPEECH": "BLOCK_NONE",
            "HARM_CATEGORY_SEXUALLY_EXPLICIT": "BLOCK_NONE",
            "HARM_CATEGORY_DANGEROUS_CONTENT": "BLOCK_NONE",
        }
        
        self.generation_config = {
            'temperature': 0.7,
            'top_p': 0.95,
            'top_k': 64,
            'max_output_tokens': 8192,
        }
        
        self.model = genai.GenerativeModel(
            model_name='gemini-2.0-flash-exp',
            generation_config=self.generation_config,
            safety_settings=self.safety_settings
        )
    
    def enhance_resume(self, position: str, resume_content: str, 
                      custom_instructions: Optional[str] = None) -> str:
        """Enhance resume - NO content restrictions"""
        
        if custom_instructions and custom_instructions.strip():
            prompt = f"""You are an expert resume writer and ATS optimization specialist.

Target Position: {position}

Current Resume:
{resume_content}

Specific Instructions:
{custom_instructions}

Your Task:
Rewrite this resume to perfectly match the {position} role. Make it compelling, ATS-optimized, and results-focused.

CRITICAL FORMATTING RULES:
1. DO NOT include any preamble, introduction, or commentary like "Here's a rewritten..." - start DIRECTLY with the candidate's name
2. Use proper plain text formatting - NO markdown, NO asterisks for bold, NO special characters
3. Use ALL CAPS for section headers (e.g., PROFESSIONAL SUMMARY, EDUCATION, SKILLS)
4. Use proper bullet points with consistent indentation
5. Keep formatting clean and professional

Structure:
[NAME IN CAPS]
[Title/Role]
Contact: [phone] | Email: [email] | LinkedIn: [url]

PROFESSIONAL SUMMARY
[2-3 sentences highlighting key qualifications]

EDUCATION
[Degree], [Institution], [Year]

CERTIFICATIONS
- [Certification 1]
- [Certification 2]

SKILLS
- Technical Skills: [list]
- Tools & Technologies: [list]
- Soft Skills: [list]

PROFESSIONAL EXPERIENCE
[Company Name] | [Location]
[Job Title] | [Dates]
- [Achievement-focused bullet point with metrics]
- [Achievement-focused bullet point with metrics]
- [Achievement-focused bullet point with metrics]

Write the complete, polished resume now. Start directly with the candidate's name."""
        else:
            prompt = f"""You are an expert resume writer and ATS optimization specialist.

Target Position: {position}

Current Resume:
{resume_content}

Your Task:
Completely rewrite and enhance this resume for the {position} role.

CRITICAL FORMATTING RULES:
1. DO NOT include any preamble or commentary - start DIRECTLY with the candidate's name
2. Use proper plain text formatting - NO markdown, NO asterisks, NO special characters
3. Use ALL CAPS for section headers only
4. Use bullet points (•) for lists with proper indentation
5. Quantify achievements with specific metrics (%, $, numbers)
6. Use strong action verbs (Led, Developed, Achieved, Implemented, Designed)
7. Keep formatting clean and scannable

Structure:
[NAME IN CAPS]
[Professional Title]
Contact: [phone] | Email: [email] | LinkedIn: [url]

PROFESSIONAL SUMMARY
[2-3 powerful sentences tailored to {position}]

EDUCATION
[Degree], [Institution], [Year]
[Relevant coursework or achievements if applicable]

CERTIFICATIONS
- [Certification name and status]

SKILLS
- Programming & Technical: [specific skills for {position}]
- Tools & Platforms: [relevant tools]
- Professional: [soft skills]

PROFESSIONAL EXPERIENCE
[Company] | [Location]
[Title] | [Dates]
- [Quantified achievement with impact]
- [Quantified achievement with impact]
- [Quantified achievement with impact]

Requirements:
1. Start IMMEDIATELY with the name - no introduction
2. Make every bullet point results-oriented with numbers
3. Optimize keywords for {position} ATS systems
4. Keep it concise - no fluff
5. Use proper spacing and clean formatting

Write the complete resume now."""
        
        try:
            response = self.model.generate_content(prompt)
            
            # Clean up the response
            result = response.text.strip()
            
            # Remove any markdown formatting
            result = result.replace('**', '')  # Remove bold markers
            result = result.replace('*', '')   # Remove italic markers
            result = result.replace('###', '') # Remove headers
            result = result.replace('##', '')
            result = result.replace('#', '')
            
            # Remove any preamble if it exists
            common_preambles = [
                "Here's a rewritten",
                "Here is a rewritten",
                "Here's the rewritten",
                "Here is the rewritten",
                "Below is a rewritten",
                "I've rewritten",
                "Here's an enhanced",
                "Here is an enhanced"
            ]
            
            for preamble in common_preambles:
                if result.lower().startswith(preamble.lower()):
                    # Find the first line break after the preamble and remove everything before it
                    first_break = result.find('\n')
                    if first_break != -1:
                        result = result[first_break:].strip()
                        # Remove any "---" separators
                        if result.startswith('---'):
                            result = result[3:].strip()
            
            return result
            
        except Exception as e:
            return f"Error: {str(e)}\n\nPlease try again or contact support."
    
    def generate_cover_letter(self, company: str, position: str, 
                            job_description: str, resume_content: str) -> str:
        """Generate cover letter - NO content restrictions"""
        
        prompt = f"""You are an expert career coach specializing in cover letters that get interviews.

Job Details:
Company: {company}
Position: {position}

Job Description:
{job_description}

Candidate's Resume:
{resume_content}

Your Task:
Write a compelling, personalized cover letter.

CRITICAL RULES:
1. NO preamble or commentary - start DIRECTLY with the date or greeting
2. NO markdown formatting - plain text only
3. NO asterisks, NO special characters
4. Professional business letter format

Structure:
[Date]

[Hiring Manager's Title]
{company}

Dear Hiring Manager,

[Opening paragraph - hook with enthusiasm and a key achievement]

[Body paragraph 1 - match 2-3 job requirements to specific accomplishments]

[Body paragraph 2 - show cultural fit and genuine interest in the role]

[Closing - strong call to action]

Sincerely,
[Candidate Name]

Requirements:
- 3-4 short paragraphs (300-350 words total)
- Professional yet conversational tone
- Specific examples from the resume
- No generic statements
- Direct and confident language

Write the complete cover letter now."""
        
        try:
            response = self.model.generate_content(prompt)
            result = response.text.strip()
            
            # Clean formatting
            result = result.replace('**', '')
            result = result.replace('*', '')
            result = result.replace('###', '')
            result = result.replace('##', '')
            result = result.replace('#', '')
            
            # Remove preambles
            common_preambles = [
                "Here's a compelling",
                "Here is a compelling",
                "Below is a",
                "Here's the cover letter",
                "Here is the cover letter"
            ]
            
            for preamble in common_preambles:
                if result.lower().startswith(preamble.lower()):
                    first_break = result.find('\n')
                    if first_break != -1:
                        result = result[first_break:].strip()
                        if result.startswith('---'):
                            result = result[3:].strip()
            
            return result
            
        except Exception as e:
            return f"Error: {str(e)}\n\nPlease try again."
    
    def provide_career_advice(self, position: str, job_description: str, 
                            resume_content: str) -> str:
        """Provide career advice - NO content restrictions"""
        
        prompt = f"""You are a senior career advisor with 20+ years of experience in recruitment.

Situation Analysis:
Target Position: {position}
Job Requirements: {job_description}
Candidate Background: {resume_content}

Your Task:
Provide comprehensive, brutally honest career advice.

CRITICAL RULES:
1. NO preamble - start DIRECTLY with the first section header
2. Use clean plain text formatting
3. Use bullet points (•) for lists
4. Be direct and specific

Structure:

GAP ANALYSIS
- What skills/experience are missing?
- How significant are these gaps?
- Are they deal-breakers or learnable?

2. COMPETITIVE ADVANTAGES
- What makes this candidate stand out?
- Which experiences are most relevant?
- What unique value do they bring?

3. ACTION PLAN (be specific!)
- Immediate actions (this week)
- Short-term goals (1-3 months)
- Skills to develop
- Courses/certifications to get
- Projects to undertake

4. APPLICATION STRATEGY
- How to position this application
- Which experiences to emphasize
- How to address gaps in cover letter/interview
- Networking suggestions

5. INTERVIEW PREPARATION
- Likely questions based on gaps
- Stories to prepare (STAR method)
- Questions to ask the interviewer

6. REALITY CHECK
- Honest assessment of candidacy strength (1-10)
- Probability of getting interview
- Timeline for readiness if not ready now

Be direct, specific, and actionable. No generic advice. Write the complete analysis now."""
        
        try:
            response = self.model.generate_content(prompt)
            result = response.text.strip()
            
            # Clean formatting
            result = result.replace('**', '')
            result = result.replace('*', '')
            result = result.replace('###', '')
            result = result.replace('##', '')
            result = result.replace('#', '')
            
            # Remove preambles
            if result.lower().startswith(('here', 'below', 'i\'ve', 'based on')):
                first_break = result.find('\n')
                if first_break != -1:
                    result = result[first_break:].strip()
            
            return result
            
        except Exception as e:
            return f"Error: {str(e)}\n\nPlease try again."