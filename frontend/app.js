// ==================== GLOBAL STATE ====================
let currentTab = 'resume';

// ==================== INITIALIZATION ====================
document.addEventListener('DOMContentLoaded', () => {
    initializeTabs();
    initializeFileUploads();
    initializeForms();
    initializeNavigation();
});

// ==================== TAB MANAGEMENT ====================
function initializeTabs() {
    const tabs = document.querySelectorAll('.tab');
    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            const tabName = tab.dataset.tab;
            switchTab(tabName);
        });
    });
}

function switchTab(tabName) {
    currentTab = tabName;
    
    // Update tab buttons
    document.querySelectorAll('.tab').forEach(tab => {
        tab.classList.toggle('active', tab.dataset.tab === tabName);
    });
    
    // Update tab contents
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.toggle('active', content.id === tabName);
    });
    
    // Update nav links
    document.querySelectorAll('.nav-link').forEach(link => {
        const href = link.getAttribute('href');
        link.classList.toggle('active', href === `#${tabName}`);
    });
}

// ==================== NAVIGATION ====================
function initializeNavigation() {
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const tabName = link.getAttribute('href').substring(1);
            switchTab(tabName);
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    });
}

// ==================== FILE UPLOAD ====================
function initializeFileUploads() {
    const fileInputs = document.querySelectorAll('input[type="file"]');
    
    fileInputs.forEach(input => {
        input.addEventListener('change', (e) => {
            const file = e.target.files[0];
            const uploadDiv = input.closest('.file-upload');
            const fileNameEl = uploadDiv.querySelector('.file-name');
            
            if (file) {
                fileNameEl.textContent = file.name;
                uploadDiv.classList.add('has-file');
            } else {
                fileNameEl.textContent = 'Click to upload or drag and drop';
                uploadDiv.classList.remove('has-file');
            }
        });
    });
}

// ==================== FORM HANDLERS ====================
function initializeForms() {
    // Resume Form
    const resumeForm = document.getElementById('resume-form');
    resumeForm.addEventListener('submit', handleResumeSubmit);
    
    // Cover Letter Form
    const coverLetterForm = document.getElementById('cover-letter-form');
    coverLetterForm.addEventListener('submit', handleCoverLetterSubmit);
    
    // Career Advisor Form
    const advisorForm = document.getElementById('advisor-form');
    advisorForm.addEventListener('submit', handleAdvisorSubmit);
    
    // Tracker Form
    const trackerForm = document.getElementById('tracker-form');
    trackerForm.addEventListener('submit', handleTrackerSubmit);
}

// ==================== RESUME ENHANCER ====================
async function handleResumeSubmit(e) {
    e.preventDefault();
    
    const position = document.getElementById('resume-position').value;
    const file = document.getElementById('resume-file').files[0];
    const text = document.getElementById('resume-text').value;
    const instructions = document.getElementById('resume-instructions').value;
    
    if (!position) {
        showToast('Please enter a target position', 'error');
        return;
    }
    
    if (!file && !text) {
        showToast('Please upload a resume or paste resume text', 'error');
        return;
    }
    
    const formData = new FormData();
    formData.append('position', position);
    formData.append('instructions', instructions);
    
    if (file) {
        formData.append('resume_file', file);
    } else {
        formData.append('resume_text', text);
    }
    
    const btn = e.target.querySelector('.btn-primary');
    setLoading(btn, true);
    
    try {
        const response = await fetch('/api/enhance-resume', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResult('resume-result', 'resume-output', data.result);
            showToast('Resume enhanced successfully!', 'success');
        } else {
            showToast(data.error || 'Failed to enhance resume', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showToast('Network error. Please try again.', 'error');
    } finally {
        setLoading(btn, false);
    }
}

// ==================== COVER LETTER GENERATOR ====================
async function handleCoverLetterSubmit(e) {
    e.preventDefault();
    
    const name = document.getElementById('cl-name').value;
    const company = document.getElementById('cl-company').value;
    const position = document.getElementById('cl-position').value;
    const jobDesc = document.getElementById('cl-job-desc').value;
    const file = document.getElementById('cl-resume-file').files[0];
    const text = document.getElementById('cl-resume-text').value;
    
    if (!name || !company || !position || !jobDesc) {
        showToast('Please fill in all required fields', 'error');
        return;
    }
    
    if (!file && !text) {
        showToast('Please upload a resume or paste resume text', 'error');
        return;
    }
    
    const formData = new FormData();
    formData.append('name', name);
    formData.append('company', company);
    formData.append('position', position);
    formData.append('job_description', jobDesc);
    
    if (file) {
        formData.append('resume_file', file);
    } else {
        formData.append('resume_text', text);
    }
    
    const btn = e.target.querySelector('.btn-primary');
    setLoading(btn, true);
    
    try {
        const response = await fetch('/api/generate-cover-letter', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResult('cover-letter-result', 'cover-letter-output', data.result);
            showToast('Cover letter generated and logged!', 'success');
        } else {
            showToast(data.error || 'Failed to generate cover letter', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showToast('Network error. Please try again.', 'error');
    } finally {
        setLoading(btn, false);
    }
}

// ==================== CAREER ADVISOR ====================
async function handleAdvisorSubmit(e) {
    e.preventDefault();
    
    const position = document.getElementById('ca-position').value;
    const jobDesc = document.getElementById('ca-job-desc').value;
    const file = document.getElementById('ca-resume-file').files[0];
    const text = document.getElementById('ca-resume-text').value;
    
    if (!position || !jobDesc) {
        showToast('Please fill in position and job description', 'error');
        return;
    }
    
    if (!file && !text) {
        showToast('Please upload a resume or paste resume text', 'error');
        return;
    }
    
    const formData = new FormData();
    formData.append('position', position);
    formData.append('job_description', jobDesc);
    
    if (file) {
        formData.append('resume_file', file);
    } else {
        formData.append('resume_text', text);
    }
    
    const btn = e.target.querySelector('.btn-primary');
    setLoading(btn, true);
    
    try {
        const response = await fetch('/api/career-advice', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResult('advisor-result', 'advisor-output', data.result);
            showToast('Career advice generated!', 'success');
        } else {
            showToast(data.error || 'Failed to generate advice', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showToast('Network error. Please try again.', 'error');
    } finally {
        setLoading(btn, false);
    }
}

// ==================== JOB TRACKER ====================
async function handleTrackerSubmit(e) {
    e.preventDefault();
    
    const name = document.getElementById('tracker-name').value;
    const position = document.getElementById('tracker-position').value;
    const company = document.getElementById('tracker-company').value;
    const status = document.getElementById('tracker-status').value;
    
    if (!name || !position || !company) {
        showToast('Please fill in all fields', 'error');
        return;
    }
    
    const btn = e.target.querySelector('.btn-primary');
    setLoading(btn, true);
    
    try {
        const response = await fetch('/api/log-application', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ name, position, company, status })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showMessage('tracker-message', data.message, 'success');
            e.target.reset();
            refreshApplications();
            showToast('Application logged successfully!', 'success');
        } else {
            showMessage('tracker-message', data.error, 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('tracker-message', 'Network error. Please try again.', 'error');
    } finally {
        setLoading(btn, false);
    }
}

async function refreshApplications() {
    try {
        const response = await fetch('/api/get-applications');
        const data = await response.json();
        
        const listContent = document.getElementById('tracker-list-content');
        
        if (data.success && data.applications.length > 0) {
            listContent.innerHTML = data.applications.map(app => `
                <div class="application-card">
                    <div class="application-title">${app.Position} at ${app.Company}</div>
                    <div class="application-meta">
                        <span>📅 ${app.Date}</span>
                        <span>👤 ${app.Name}</span>
                    </div>
                    <span class="application-status ${getStatusClass(app.Status)}">${app.Status}</span>
                </div>
            `).join('');
        } else {
            listContent.innerHTML = '<p class="empty-state">No applications logged yet. Cover letter generations are auto-logged here!</p>';
        }
    } catch (error) {
        console.error('Error:', error);
        showToast('Failed to load applications', 'error');
    }
}

function getStatusClass(status) {
    const statusMap = {
        'Applied': 'status-applied',
        'Interview Scheduled': 'status-interview',
        'Interviewed': 'status-interview',
        'Offer Received': 'status-offer',
        'Rejected': 'status-rejected',
        'Withdrawn': 'status-rejected'
    };
    return statusMap[status] || 'status-applied';
}

// ==================== UTILITY FUNCTIONS ====================
function displayResult(containerId, outputId, content) {
    const container = document.getElementById(containerId);
    const output = document.getElementById(outputId);
    
    output.textContent = content;
    container.classList.remove('hidden');
    
    // Smooth scroll to result
    container.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function showMessage(elementId, message, type) {
    const messageEl = document.getElementById(elementId);
    messageEl.textContent = message;
    messageEl.className = `message ${type}`;
    messageEl.classList.remove('hidden');
    
    setTimeout(() => {
        messageEl.classList.add('hidden');
    }, 5000);
}

function showToast(message, type = 'info') {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    
    const icon = type === 'success' ? '✓' : type === 'error' ? '✕' : 'ℹ';
    toast.innerHTML = `<strong>${icon}</strong> <span>${message}</span>`;
    
    container.appendChild(toast);
    
    setTimeout(() => {
        toast.style.animation = 'slideIn 0.3s ease-out reverse';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

function setLoading(button, isLoading) {
    if (isLoading) {
        button.classList.add('loading');
        button.disabled = true;
    } else {
        button.classList.remove('loading');
        button.disabled = false;
    }
}

function copyToClipboard(elementId) {
    const element = document.getElementById(elementId);
    const text = element.textContent;
    
    navigator.clipboard.writeText(text).then(() => {
        showToast('Copied to clipboard!', 'success');
    }).catch(() => {
        showToast('Failed to copy', 'error');
    });
}

// Auto-refresh applications on tracker tab
setInterval(() => {
    if (currentTab === 'tracker') {
        refreshApplications();
    }
}, 30000); // Every 30 seconds