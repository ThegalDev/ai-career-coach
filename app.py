"""
Flask Backend for AI Career Coach
Handles API requests and serves the frontend
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
from utils.gemini_helper import GeminiHelper
from utils.sheets_helper import SheetsHelper
from utils.pdf_helper import extract_text_from_file

# Initialize Flask app
app = Flask(__name__, 
            static_folder='frontend',
            template_folder='frontend')
CORS(app)
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB max file size
app.config['UPLOAD_FOLDER'] = 'temp_uploads'

# Create upload folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize helpers
try:
    gemini = GeminiHelper()
    sheets = SheetsHelper()
    print("✅ Application initialized successfully!")
except Exception as e:
    print(f"❌ Error initializing application: {str(e)}")
    raise

# ==================== ROUTES ====================

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/styles.css')
def styles():
    """Serve CSS file"""
    return send_from_directory('frontend', 'styles.css')

@app.route('/app.js')
def javascript():
    """Serve JavaScript file"""
    return send_from_directory('frontend', 'app.js')

@app.route('/api/enhance-resume', methods=['POST'])
def enhance_resume():
    """Enhance resume endpoint"""
    try:
        position = request.form.get('position', '').strip()
        instructions = request.form.get('instructions', '').strip()
        
        if not position:
            return jsonify({'success': False, 'error': 'Position is required'}), 400
        
        # Get resume content from file or text
        resume_content = None
        if 'resume_file' in request.files:
            file = request.files['resume_file']
            if file.filename:
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                resume_content = extract_text_from_file(filepath)
                os.remove(filepath)  # Clean up
        
        if not resume_content:
            resume_content = request.form.get('resume_text', '').strip()
        
        if not resume_content:
            return jsonify({'success': False, 'error': 'Resume content is required'}), 400
        
        # Generate enhanced resume
        result = gemini.enhance_resume(position, resume_content, instructions)
        
        return jsonify({
            'success': True,
            'result': result
        })
        
    except Exception as e:
        print(f"Error in enhance_resume: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/generate-cover-letter', methods=['POST'])
def generate_cover_letter():
    """Generate cover letter endpoint"""
    try:
        name = request.form.get('name', '').strip()
        company = request.form.get('company', '').strip()
        position = request.form.get('position', '').strip()
        job_description = request.form.get('job_description', '').strip()
        
        if not all([name, company, position, job_description]):
            return jsonify({'success': False, 'error': 'All fields are required'}), 400
        
        # Get resume content
        resume_content = None
        if 'resume_file' in request.files:
            file = request.files['resume_file']
            if file.filename:
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                resume_content = extract_text_from_file(filepath)
                os.remove(filepath)
        
        if not resume_content:
            resume_content = request.form.get('resume_text', '').strip()
        
        if not resume_content:
            return jsonify({'success': False, 'error': 'Resume content is required'}), 400
        
        # Generate cover letter
        result = gemini.generate_cover_letter(company, position, job_description, resume_content)
        
        # Log to Google Sheets
        if sheets.enabled:
            log_result = sheets.log_application(name, position, company)
            result += f"\n\n---\n\n{log_result}"
        
        return jsonify({
            'success': True,
            'result': result
        })
        
    except Exception as e:
        print(f"Error in generate_cover_letter: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/career-advice', methods=['POST'])
def career_advice():
    """Career advice endpoint"""
    try:
        position = request.form.get('position', '').strip()
        job_description = request.form.get('job_description', '').strip()
        
        if not all([position, job_description]):
            return jsonify({'success': False, 'error': 'Position and job description are required'}), 400
        
        # Get resume content
        resume_content = None
        if 'resume_file' in request.files:
            file = request.files['resume_file']
            if file.filename:
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                resume_content = extract_text_from_file(filepath)
                os.remove(filepath)
        
        if not resume_content:
            resume_content = request.form.get('resume_text', '').strip()
        
        if not resume_content:
            return jsonify({'success': False, 'error': 'Resume content is required'}), 400
        
        # Generate career advice
        result = gemini.provide_career_advice(position, job_description, resume_content)
        
        return jsonify({
            'success': True,
            'result': result
        })
        
    except Exception as e:
        print(f"Error in career_advice: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/log-application', methods=['POST'])
def log_application():
    """Log job application to Google Sheets"""
    try:
        data = request.get_json()
        
        name = data.get('name', '').strip()
        position = data.get('position', '').strip()
        company = data.get('company', '').strip()
        status = data.get('status', 'Applied').strip()
        
        if not all([name, position, company]):
            return jsonify({'success': False, 'error': 'Name, position, and company are required'}), 400
        
        # Log to Google Sheets
        result = sheets.log_application(name, position, company, status)
        
        if result.startswith('✅'):
            return jsonify({
                'success': True,
                'message': result
            })
        else:
            return jsonify({
                'success': False,
                'error': result
            })
        
    except Exception as e:
        print(f"Error in log_application: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/get-applications', methods=['GET'])
def get_applications():
    """Get recent job applications from Google Sheets"""
    try:
        if not sheets.enabled:
            return jsonify({
                'success': False,
                'error': 'Job tracker is disabled',
                'applications': []
            })
        
        # Get recent applications (last 10)
        records = sheets.sheet.get_all_records()
        
        # Return most recent first
        recent_apps = records[-10:] if len(records) > 10 else records
        recent_apps.reverse()
        
        return jsonify({
            'success': True,
            'applications': recent_apps
        })
        
    except Exception as e:
        print(f"Error in get_applications: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e),
            'applications': []
        })

@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large error"""
    return jsonify({'success': False, 'error': 'File too large. Maximum size is 5MB'}), 413

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'success': False, 'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'success': False, 'error': 'Internal server error'}), 500

# ==================== MAIN ====================

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 AI Career Coach Server Starting...")
    print("="*50)
    print(f"📂 Upload folder: {app.config['UPLOAD_FOLDER']}")
    print(f"🤖 Gemini AI: {'✅ Enabled' if gemini else '❌ Disabled'}")
    print(f"📊 Google Sheets: {'✅ Enabled' if sheets.enabled else '❌ Disabled'}")
    print("="*50)
    print("\n🌐 Server running at: http://127.0.0.1:5000")
    print("Press CTRL+C to stop\n")
    
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

  

