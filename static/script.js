// === Configuration ===
const API_BASE = 'http://localhost:5001/api';
let currentTab = 'text-gen';

// === Tab Switching ===
function switchTab(tabName, buttonElement = null) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    
    // Show selected tab
    document.getElementById(tabName).classList.add('active');
    
    // Update button states
    document.querySelectorAll('.tab-button').forEach(btn => {
        btn.classList.remove('active');
    });
    
    // Mark the clicked button as active
    if (buttonElement) {
        buttonElement.classList.add('active');
    } else {
        // Find and mark the button with matching onclick
        const buttons = document.querySelectorAll('.tab-button');
        buttons.forEach(btn => {
            if (btn.onclick && btn.onclick.toString().includes(`'${tabName}'`)) {
                btn.classList.add('active');
            }
        });
    }
    
    currentTab = tabName;
}

// === Loading Indicator ===
function showLoading(show = true) {
    const loader = document.getElementById('loadingIndicator');
    if (show) {
        loader.classList.add('active');
    } else {
        loader.classList.remove('active');
    }
}

// === Result Display ===
function displayResult(elementId, data, isHTML = false) {
    const resultBox = document.getElementById(elementId);
    resultBox.classList.add('active');
    
    if (isHTML) {
        resultBox.innerHTML = data;
    } else {
        resultBox.innerHTML = data;
    }
}

// === Text Generation ===
async function generateText() {
    const trainingText = document.getElementById('trainingText').value;
    const startWord = document.getElementById('startWord').value;
    const length = document.getElementById('textLength').value;
    
    if (!trainingText || !startWord) {
        alert('Please enter training text and start word');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch(`${API_BASE}/generate/text`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                text: trainingText,
                start_word: startWord,
                method: 'markov',
                length: parseInt(length)
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResult('genResult', `
                <p><strong>Generated Text:</strong></p>
                <p style="font-size: 1.1rem; line-height: 1.8; color: #1e3c72;">
                    ${data.generated_text}
                </p>
                <p style="margin-top: 1rem; color: #777; font-size: 0.9rem;">
                    <strong>Words:</strong> ${data.length}
                </p>
            `, true);
        } else {
            displayResult('genResult', `<p style="color: red;">Error: ${data.error}</p>`, true);
        }
    } catch (error) {
        displayResult('genResult', `<p style="color: red;">Error: ${error.message}</p>`, true);
    } finally {
        showLoading(false);
    }
}

// === Sentiment Analysis ===
async function analyzeSentiment() {
    const text = document.getElementById('sentimentText').value;
    
    if (!text) {
        alert('Please enter text to analyze');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch(`${API_BASE}/analyze/sentiment`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text })
        });
        
        const data = await response.json();
        
        if (data.success) {
            const sentiment = data.sentiment;
            const emoji = sentiment.final_sentiment === 'positive' ? '😊' : 
                          sentiment.final_sentiment === 'negative' ? '😔' : '😐';
            
            displayResult('sentimentResult', `
                <p><strong>Sentiment:</strong> ${sentiment.final_sentiment.toUpperCase()} ${emoji}</p>
                <p><strong>Confidence:</strong> ${sentiment.confidence}%</p>
                <p><strong>Summary:</strong> ${sentiment.summary}</p>
                <hr style="margin: 1rem 0;">
                <p><strong>VADER Analysis:</strong></p>
                <p>Compound Score: ${sentiment.vader.compound_score}</p>
                <p>Positive: ${sentiment.vader.positive} | Negative: ${sentiment.vader.negative} | Neutral: ${sentiment.vader.neutral}</p>
            `, true);
        } else {
            displayResult('sentimentResult', `<p style="color: red;">Error: ${data.error}</p>`, true);
        }
    } catch (error) {
        displayResult('sentimentResult', `<p style="color: red;">Error: ${error.message}</p>`, true);
    } finally {
        showLoading(false);
    }
}

// === Grammar Check ===
async function checkGrammar() {
    const text = document.getElementById('grammarText').value;
    
    if (!text) {
        alert('Please enter text to check');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch(`${API_BASE}/analyze/grammar`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text })
        });
        
        const data = await response.json();
        
        if (data.success) {
            const analysis = data.analysis;
            let errorsHTML = `<p><strong>Grammar Score:</strong> ${analysis.grammar_score}/100</p>`;
            errorsHTML += `<p><strong>Errors Found:</strong> ${analysis.total_issues}</p>`;
            
            if (analysis.improvements && analysis.improvements.length > 0) {
                errorsHTML += `<div style="margin-top: 1rem;">
                    <p><strong>Corrections Needed:</strong></p>`;
                analysis.improvements.slice(0, 5).forEach(error => {
                    errorsHTML += `
                        <div style="background: #fff3cd; padding: 0.75rem; margin: 0.5rem 0; border-radius: 8px;">
                            <p><strong>Error:</strong> ${error.error}</p>
                            <p><strong>Issue:</strong> ${error.explanation}</p>
                            <p><strong>Suggestion:</strong> ${error.suggestions.join(', ')}</p>
                        </div>
                    `;
                });
                errorsHTML += `</div>`;
            }
            
            errorsHTML += `<hr style="margin: 1rem 0;">
                <p><strong>Corrected Text:</strong></p>
                <p style="font-style: italic; color: #555;">${analysis.corrected_text}</p>`;
            
            displayResult('grammarResult', errorsHTML, true);
        } else {
            displayResult('grammarResult', `<p style="color: red;">Error: ${data.error}</p>`, true);
        }
    } catch (error) {
        displayResult('grammarResult', `<p style="color: red;">Error: ${error.message}</p>`, true);
    } finally {
        showLoading(false);
    }
}

// === Extract Keywords ===
async function extractKeywords() {
    const text = document.getElementById('keywordText').value;
    const numKeywords = document.getElementById('keywordCount').value;
    
    if (!text) {
        alert('Please enter text');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch(`${API_BASE}/analyze/keywords`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text, num_keywords: parseInt(numKeywords) })
        });
        
        const data = await response.json();
        
        if (data.success) {
            let keywordHTML = `<p><strong>Keywords Found:</strong> ${data.keywords.length}</p>`;
            keywordHTML += `<div style="margin-top: 1rem;">`;
            data.keywords.forEach((keyword, index) => {
                keywordHTML += `
                    <span style="display: inline-block; background: linear-gradient(135deg, #1e3c72, #2a5298); 
                                 color: white; padding: 0.5rem 1rem; margin: 0.3rem; border-radius: 20px; 
                                 font-size: 0.9rem;">
                        ${keyword}
                    </span>
                `;
            });
            keywordHTML += `</div>`;
            
            if (data.entities.length > 0) {
                keywordHTML += `<hr style="margin: 1rem 0;">
                    <p><strong>Named Entities:</strong></p>
                    <p>${data.entities.slice(0, 10).join(', ')}</p>`;
            }
            
            displayResult('keywordResult', keywordHTML, true);
        }
    } catch (error) {
        displayResult('keywordResult', `<p style="color: red;">Error: ${error.message}</p>`, true);
    } finally {
        showLoading(false);
    }
}

// === Summarize Text ===
async function summarizeText() {
    const text = document.getElementById('summarizeText').value;
    
    if (!text) {
        alert('Please enter text to summarize');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch(`${API_BASE}/analyze/summarize`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text, ratio: 0.33 })
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResult('summarizeResult', `
                <p><strong>Original Length:</strong> ${data.original_length} characters</p>
                <p><strong>Summary Length:</strong> ${data.summary_length} characters</p>
                <p><strong>Compression:</strong> ${Math.round((1 - data.summary_length / data.original_length) * 100)}%</p>
                <hr style="margin: 1rem 0;">
                <p><strong>Summary:</strong></p>
                <p style="font-size: 1rem; line-height: 1.8; color: #555;">
                    ${data.summary}
                </p>
            `, true);
        }
    } catch (error) {
        displayResult('summarizeResult', `<p style="color: red;">Error: ${error.message}</p>`, true);
    } finally {
        showLoading(false);
    }
}

// === Translate Text ===
async function translateText() {

    const text = document.getElementById("translateText").value.trim();
    const targetLanguage = document.getElementById("language").value;

    if (!text) {
        document.getElementById("translatedOutput").innerText = "Please enter text to translate.";
        return;
    }

    console.log("Selected language:", targetLanguage);

    try {
        const response = await fetch("/translate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                text: text,
                target_language: targetLanguage
            })
        });

        const data = await response.json();
        console.log(data);

        if (!response.ok || !data.success) {
            const message = data.error || "Translation failed. Please try again.";
            document.getElementById("translatedOutput").innerText = `Error: ${message}`;
            return;
        }

        document.getElementById("translatedOutput").innerText = data.translated_text || "";
    } catch (error) {
        document.getElementById("translatedOutput").innerText = `Error: ${error.message}`;
    }
}

// === Writing Assistant ===
async function processWriting() {
    const text = document.getElementById('writingText').value;
    const option = document.getElementById('writingOption').value;
    
    if (!text) {
        alert('Please enter text');
        return;
    }
    
    showLoading(true);
    
    try {
        const endpoint = {
            'improve': '/writing/improve',
            'professional': '/writing/professional',
            'casual': '/writing/casual',
            'simplify': '/writing/simplify',
            'expand': '/writing/expand',
            'vocabulary': '/writing/vocabulary',
            'grammar': '/writing/grammar-fix'
        }[option];
        
        const response = await fetch(`${API_BASE}${endpoint}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text })
        });
        
        const data = await response.json();
        showLoading(false);
        
        if (data.success) {
            let html = `<h4>${capitalize(option.replace(/_/g, ' '))}</h4>`;
            html += `<p><strong>Original:</strong></p><p>${text}</p>`;
            html += `<p><strong>Result:</strong></p><p>${data.rewritten || data.improved || data.corrected || data.simplified || data.expanded || ''}</p>`;
            if (data.suggestions) html += `<p><strong>Suggestions:</strong> ${data.suggestions.join(', ')}</p>`;
            displayResult('writingResult', html, true);
        }
    } catch (error) {
        showLoading(false);
        alert('Error: ' + error.message);
    }
}

// === Document Analyzer ===
async function analyzeDocument() {
    const fileInput = document.getElementById('docFile');
    const text = document.getElementById('docText').value;
    
    showLoading(true);
    
    try {
        let data;
        
        if (fileInput.files.length > 0) {
            const formData = new FormData();
            formData.append('file', fileInput.files[0]);
            
            const response = await fetch(`${API_BASE}/analyzer/upload`, {
                method: 'POST',
                body: formData
            });
            data = await response.json();
        } else if (text) {
            const response = await fetch(`${API_BASE}/analyzer/analyze`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text })
            });
            data = await response.json();
        } else {
            alert('Please upload a file or paste text');
            showLoading(false);
            return;
        }
        
        showLoading(false);
        
        if (data.success) {
            const report = data.report;
            let html = '<div class="analysis-report">';
            html += `<h4>Document Analysis Report</h4>`;
            html += `<p><strong>Words:</strong> ${report.document_stats.word_count}</p>`;
            html += `<p><strong>Readability Score:</strong> ${report.document_stats.readability_score.toFixed(1)}</p>`;
            html += `<p><strong>Sentiment:</strong> ${report.sentiment.sentiment}</p>`;
            html += `<p><strong>Grammar Quality:</strong> ${report.grammar.grammar_quality}</p>`;
            displayResult('docResult', html, true);
        }
    } catch (error) {
        showLoading(false);
        alert('Error: ' + error.message);
    }
}

// === Resume Analyzer ===
async function analyzeResume() {
    const fileInput = document.getElementById('resumeFile');
    const text = document.getElementById('resumeText').value;
    
    showLoading(true);
    
    try {
        let data;
        
        if (fileInput.files.length > 0) {
            const formData = new FormData();
            formData.append('file', fileInput.files[0]);
            
            const response = await fetch(`${API_BASE}/resume/upload`, {
                method: 'POST',
                body: formData
            });
            data = await response.json();
        } else if (text) {
            const response = await fetch(`${API_BASE}/resume/analyze`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text })
            });
            data = await response.json();
        } else {
            alert('Please upload a file or paste resume text');
            showLoading(false);
            return;
        }
        
        showLoading(false);
        
        if (data.success) {
            const report = data.report;
            const atsScore = report.ats_score;
            let html = '<div class="resume-report">';
            html += `<h4>Resume Analysis Report</h4>`;
            html += `<div class="progress-bar">
                <div class="progress-fill" style="width: ${atsScore.percentage}%"></div>
                <span>ATS Score: ${atsScore.percentage.toFixed(1)}%</span>
            </div>`;
            html += `<p><strong>Quality:</strong> ${report.overall_quality.quality}</p>`;
            html += `<p><strong>Found Skills:</strong> ${report.skills_analysis.found_skills.join(', ')}</p>`;
            if (report.improvements.suggestions.length > 0) {
                html += `<p><strong>Improvements:</strong></p><ul>`;
                report.improvements.suggestions.forEach(s => html += `<li>${s}</li>`);
                html += `</ul>`;
            }
            displayResult('resumeResult', html, true);
        }
    } catch (error) {
        showLoading(false);
        alert('Error: ' + error.message);
    }
}

// === Email Generator ===
async function generateEmail() {
    const type = document.getElementById('emailType').value;
    const recipient = document.getElementById('emailRecipient').value;
    
    if (!recipient) {
        alert('Please enter recipient name');
        return;
    }
    
    showLoading(true);
    
    try {
        const params = { sender_name: 'User', recipient };
        
        if (type === 'leave_letter') {
            params.start_date = prompt('Start date (YYYY-MM-DD):') || '2026-07-15';
            params.end_date = prompt('End date (YYYY-MM-DD):') || '2026-07-20';
            params.reason = prompt('Reason for leave:') || 'Personal leave';
            params.colleague = prompt('Colleague to hand over to:') || 'John Doe';
        } else if (type === 'complaint_letter') {
            params.subject = prompt('Complaint subject:') || 'Service issue';
            params.details = prompt('Complaint details:') || 'Please provide details';
            params.impact = prompt('Impact of issue:') || 'Affected service quality';
        }
        
        const response = await fetch(`${API_BASE}/email/generate`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ type, params })
        });
        
        const data = await response.json();
        showLoading(false);
        
        if (data.success) {
            let html = `<h4>${data.type}</h4>`;
            html += `<p><strong>Subject:</strong> ${data.subject}</p>`;
            html += `<p><strong>Email:</strong></p><pre>${data.body}</pre>`;
            displayResult('emailResult', html, true);
        }
    } catch (error) {
        showLoading(false);
        alert('Error: ' + error.message);
    }
}

// === Speech Generator ===
async function generateSpeech() {
    const type = document.getElementById('speechType').value;
    const topic = document.getElementById('speechTopic').value;
    
    if (!topic) {
        alert('Please enter a topic');
        return;
    }
    
    showLoading(true);
    
    try {
        let endpoint = '';
        let payload = { topic };
        
        switch(type) {
            case '1_minute':
                endpoint = '/speech/1-minute';
                break;
            case '3_minute':
                endpoint = '/speech/3-minute';
                break;
            case 'seminar':
                endpoint = '/speech/seminar';
                payload.audience = 'general audience';
                break;
            case 'presentation':
                endpoint = '/speech/presentation';
                payload.title = topic;
                payload.topics = [topic];
                break;
            case 'college':
                endpoint = '/speech/college-presentation';
                payload.subject = 'General Studies';
                break;
        }
        
        const response = await fetch(`${API_BASE}${endpoint}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        
        const data = await response.json();
        showLoading(false);
        
        if (data.success) {
            let html = `<h4>${data.type}</h4>`;
            html += `<p><strong>Duration:</strong> ${data.duration}</p>`;
            html += `<p><strong>Speech:</strong></p><pre>${data.speech || data.presentation || data.content}</pre>`;
            displayResult('speechResult', html, true);
        }
    } catch (error) {
        showLoading(false);
        alert('Error: ' + error.message);
    }
}

// === Question Generator ===
async function generateQuestions() {
    const type = document.getElementById('questionType').value;
    const topic = document.getElementById('questionTopic').value;
    const count = document.getElementById('questionCount').value;
    
    if (!topic) {
        alert('Please enter a topic');
        return;
    }
    
    showLoading(true);
    
    try {
        const endpoint = `/question/${type}`;
        
        const response = await fetch(`${API_BASE}${endpoint}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ topic, num_questions: parseInt(count) })
        });
        
        const data = await response.json();
        showLoading(false);
        
        if (data.success) {
            let html = `<h4>${data.type}</h4>`;
            html += `<p><strong>Total Questions:</strong> ${data.total_questions}</p>`;
            html += `<div class="questions-list">`;
            data.questions.forEach(q => {
                html += `<div class="question-item">`;
                html += `<p><strong>Q${q.id}:</strong> ${q.question}</p>`;
                if (q.options) {
                    html += `<ul>`;
                    q.options.forEach(opt => html += `<li>${opt}</li>`);
                    html += `</ul>`;
                }
                html += `</div>`;
            });
            html += `</div>`;
            displayResult('questionResult', html, true);
        }
    } catch (error) {
        showLoading(false);
        alert('Error: ' + error.message);
    }
}

// === Tone Detector ===
async function detectTone() {
    const text = document.getElementById('toneText').value;
    
    if (!text) {
        alert('Please enter text');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch(`${API_BASE}/tone/detect`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text })
        });
        
        const data = await response.json();
        showLoading(false);
        
        if (data.success) {
            let html = `<h4>Tone Detection Result</h4>`;
            html += `<p><strong>Detected Tone:</strong> ${data.detected_tone}</p>`;
            html += `<p><strong>Confidence:</strong> ${data.confidence}%</p>`;
            displayResult('toneResult', html, true);
        }
    } catch (error) {
        showLoading(false);
        alert('Error: ' + error.message);
    }
}

// === Tone Converter ===
async function convertTone() {
    const text = document.getElementById('toneText').value;
    const targetTone = document.getElementById('convertTone').value;
    
    if (!text || !targetTone) {
        alert('Please enter text and select target tone');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch(`${API_BASE}/tone/convert`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text, target_tone: targetTone })
        });
        
        const data = await response.json();
        showLoading(false);
        
        if (data.success) {
            let html = `<h4>Tone Conversion Result</h4>`;
            html += `<p><strong>Original:</strong></p><p>${data.original}</p>`;
            html += `<p><strong>Converted (${data.target_tone}):</strong></p><p>${data.converted}</p>`;
            displayResult('toneResult', html, true);
        }
    } catch (error) {
        showLoading(false);
        alert('Error: ' + error.message);
    }
}

// === Contradiction Detector ===
async function detectContradiction() {
    const text1 = document.getElementById('para1').value;
    const text2 = document.getElementById('para2').value;
    
    if (!text1 || !text2) {
        alert('Please enter both paragraphs');
        return;
    }
    
    showLoading(true);
    
    try {
        const response = await fetch(`${API_BASE}/contradiction/report`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text1, text2 })
        });
        
        const data = await response.json();
        showLoading(false);
        
        if (data.success) {
            const report = data;
            let html = `<h4>Contradiction Analysis Report</h4>`;
            html += `<p><strong>Verdict:</strong> ${report.overall_analysis.verdict}</p>`;
            html += `<p><strong>Suggestion:</strong> ${report.overall_analysis.suggestion}</p>`;
            html += `<p><strong>Contradictions Found:</strong> ${report.contradictions.contradictions_found}</p>`;
            if (report.contradictions.contradictions.length > 0) {
                html += `<p><strong>Details:</strong></p><ul>`;
                report.contradictions.contradictions.forEach(c => {
                    html += `<li>${c.type}: ${c.description || c.term1 + ' vs ' + c.term2}</li>`;
                });
                html += `</ul>`;
            }
            displayResult('contradictionResult', html, true);
        }
    } catch (error) {
        showLoading(false);
        alert('Error: ' + error.message);
    }
}

// === History ===
async function loadHistory() {
    const filter = document.getElementById('historyFilter').value;
    const userId = localStorage.getItem('user_id');
    
    if (!userId) {
        alert('Please log in to view history');
        return;
    }
    
    showLoading(true);
    
    try {
        // This would require a backend endpoint to fetch history
        // For now, show placeholder
        showLoading(false);
        let html = `<h4>User History</h4>`;
        html += `<p>Feature coming soon. Your history will be saved here.</p>`;
        displayResult('historyResult', html, true);
    } catch (error) {
        showLoading(false);
        alert('Error: ' + error.message);
    }
}

// === Utility Functions ===

function capitalize(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
}

function scrollToTools() {
    document.getElementById('tools').scrollIntoView({ behavior: 'smooth' });
}

// === Authentication Functions ===
function logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('user_id');
    alert('Logged out successfully!');
    window.location.href = '/';
}

function checkAuthentication() {
    const token = localStorage.getItem('token');
    const loginBtn = document.getElementById('loginBtn');
    const signupBtn = document.getElementById('signupBtn');
    const logoutBtn = document.getElementById('logoutBtn');

    if (token && loginBtn && signupBtn && logoutBtn) {
        loginBtn.style.display = 'none';
        signupBtn.style.display = 'none';
        logoutBtn.style.display = 'inline-block';
    } else if (loginBtn && signupBtn && logoutBtn) {
        loginBtn.style.display = 'inline-block';
        signupBtn.style.display = 'inline-block';
        logoutBtn.style.display = 'none';
    }
}

// === Initialize on Page Load ===
document.addEventListener('DOMContentLoaded', () => {
    // Set first tab as active
    switchTab('text-gen');
    // Check authentication status
    checkAuthentication();
});