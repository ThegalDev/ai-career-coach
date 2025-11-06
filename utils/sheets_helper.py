"""
Google Sheets Helper Module
Manages job application tracking in Google Sheets
"""

import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

class SheetsHelper:
    """Helper class for Google Sheets operations"""
    
    def __init__(self):
        """Initialize Google Sheets connection"""
        try:
            # Define the scope
            scope = [
                'https://spreadsheets.google.com/feeds',
                'https://www.googleapis.com/auth/drive'
            ]
            
            # Check if credentials file exists
            if not os.path.exists('credentials.json'):
                self.client = None
                self.enabled = False
                print("⚠️ credentials.json not found. Job tracker will be disabled.")
                return
            
            # Authorize credentials
            creds = ServiceAccountCredentials.from_json_keyfile_name(
                'credentials.json', scope
            )
            self.client = gspread.authorize(creds)
            
            # Get sheet ID from environment
            sheet_id = os.getenv('GOOGLE_SHEET_ID')
            if not sheet_id:
                self.enabled = False
                print("⚠️ GOOGLE_SHEET_ID not found. Job tracker will be disabled.")
                return
            
            # Open the sheet
            self.sheet = self.client.open_by_key(sheet_id).sheet1
            self.enabled = True
            
            # Ensure headers exist
            self._setup_headers()
            
        except Exception as e:
            self.client = None
            self.enabled = False
            print(f"⚠️ Could not connect to Google Sheets: {str(e)}")
            print("Job tracker will be disabled.")
    
    def _setup_headers(self):
        """Ensure the sheet has proper headers"""
        try:
            headers = self.sheet.row_values(1)
            if not headers or len(headers) < 5:
                self.sheet.update('A1:E1', [[
                    'Name', 'Position', 'Company', 'Date', 'Status'
                ]])
        except Exception as e:
            print(f"Error setting up headers: {str(e)}")
    
    def log_application(self, name: str, position: str, company: str, 
                       status: str = "Applied") -> str:
        """
        Log a job application to the sheet
        
        Args:
            name: Applicant name
            position: Job position
            company: Company name
            status: Application status (default: "Applied")
            
        Returns:
            Success or error message
        """
        if not self.enabled:
            return "⚠️ Job tracker is disabled. Check your Google Sheets setup."
        
        try:
            # Get current date
            current_date = datetime.now().strftime("%Y-%m-%d")
            
            # Append row
            row = [name, position, company, current_date, status]
            self.sheet.append_row(row)
            
            return f"✅ Successfully logged application for {position} at {company}!"
            
        except Exception as e:
            return f"❌ Error logging application: {str(e)}"
    
    def get_recent_applications(self, limit: int = 10) -> str:
        """
        Get recent applications from the sheet
        
        Args:
            limit: Number of recent applications to retrieve
            
        Returns:
            Formatted string of recent applications
        """
        if not self.enabled:
            return "⚠️ Job tracker is disabled."
        
        try:
            # Get all records
            records = self.sheet.get_all_records()
            
            if not records:
                return "No applications logged yet."
            
            # Get most recent applications
            recent = records[-limit:] if len(records) > limit else records
            recent.reverse()  # Most recent first
            
            # Format output
            output = "📊 **Recent Applications:**\n\n"
            for record in recent:
                output += f"• **{record.get('Position', 'N/A')}** at {record.get('Company', 'N/A')}\n"
                output += f"  Date: {record.get('Date', 'N/A')} | Status: {record.get('Status', 'N/A')}\n\n"
            
            return output
            
        except Exception as e:
            return f"❌ Error retrieving applications: {str(e)}"