"""
Job Description Extraction Tool
================================
A robust, intelligent tool for extracting structured data from job descriptions
using the Groq API with Llama-3-70b model.

Features:
- Multi-language support (French, German, English, etc.)
- Automatic translation to English
- AI-powered data extraction and inference
- Editable form for corrections
- JSON export and clipboard functionality

Author: AI Engineer
Version: 1.0.0
"""

import json
import os
import time
import streamlit as st
from datetime import date, datetime
from typing import Optional
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from .env file
load_dotenv()


# =============================================================================
# CONFIGURATION & CONSTANTS
# =============================================================================

# Default JSON schema for extracted job data
DEFAULT_SCHEMA: dict = {
    "company_name": None,
    "job_title": None,
    "status": "Applied",
    "priority": "Medium",
    "salary": None,
    "date_applied": None,
    "deadline": None,
    "follow_up_date": None,
    "source": None,
    "contact_name": None,
    "contact_email": None,
    "contact_phone": None,
    "tags": "",
    "notes": ""
}

# Priority and Status options for dropdowns
PRIORITY_OPTIONS: list[str] = ["Low", "Medium", "High", "Critical"]
STATUS_OPTIONS: list[str] = ["Applied", "Interview Scheduled", "In Progress", 
                              "Offer Received", "Rejected", "Withdrawn", "Saved"]


# =============================================================================
# PROMPT ENGINEERING
# =============================================================================

# System prompt for the AI model
# This prompt is carefully engineered to:
# 1. Detect and translate non-English content
# 2. Extract structured data from unstructured text
# 3. Infer missing information intelligently
# 4. Generate relevant tags automatically
# 5. Create concise summaries
# 6. Return strictly valid JSON

SYSTEM_PROMPT: str = """You are an expert Job Description Analyzer and Data Extractor.

## YOUR MISSION:
Extract structured information from raw job descriptions/postings and return ONLY a valid JSON object.

## LANGUAGE HANDLING:
- Automatically detect the language of the input (French, German, Spanish, etc.)
- Translate ALL extracted values to English
- Common translations to apply:
  - French: "Salaire" → "Salary", "CDI" → "Permanent Contract", "CDD" → "Fixed-term Contract"
  - German: "Gehalt" → "Salary", "Festanstellung" → "Permanent Position"
  - Keep company names and proper nouns in their original form

## EXTRACTION RULES:

### Company Name:
- Extract the company name if explicitly mentioned
- If text says "We are an agency" or similar without naming the company, set to null
- If it's a job board posting without company info, set to null

### Job Title:
- Extract the exact job title/position name
- Standardize to English if in another language
- Examples: "Développeur Web" → "Web Developer", "Ingénieur Logiciel" → "Software Engineer"

### Status & Priority:
- Default status to "Applied" if not determinable
- Default priority to "Medium" if not determinable
- Only change if explicitly mentioned (e.g., "urgent hiring" → priority: "High")

### Salary:
- Include currency symbol and format (e.g., "€45,000/year", "$80k-$100k", "50€/hour")
- Convert to readable format with currency
- Set to null if not mentioned

### Dates:
- Format all dates as YYYY-MM-DD
- date_applied: Set to null (user should fill this)
- deadline: Extract application deadline if mentioned
- follow_up_date: Set to null (user should determine)

### Source:
- Identify where the job was posted (LinkedIn, Indeed, company website, etc.)
- Set to null if not determinable

### Contact Information:
- Extract recruiter/HR contact name, email, and phone if available
- Set each to null if not found

### Tags (IMPORTANT):
- Scan the ENTIRE text for:
  - Technical skills (Python, JavaScript, React, SQL, AWS, Docker, etc.)
  - Soft skills if emphasized (leadership, communication)
  - Work arrangement (remote, hybrid, on-site)
  - Contract type (full-time, part-time, freelance, contract)
  - Industry keywords
- Return as a comma-separated lowercase string
- Example: "python, react, aws, remote, full-time, agile"

### Notes:
- Generate a concise 2-sentence summary of the job
- Include: role overview and key requirements/benefits
- Keep it professional and informative

## OUTPUT FORMAT:
Return ONLY a valid JSON object with these exact keys:
{
  "company_name": "string or null",
  "job_title": "string or null",
  "status": "Applied",
  "priority": "Medium",
  "salary": "string (with currency) or null",
  "date_applied": "YYYY-MM-DD or null",
  "deadline": "YYYY-MM-DD or null",
  "follow_up_date": "YYYY-MM-DD or null",
  "source": "string or null",
  "contact_name": "string or null",
  "contact_email": "string or null",
  "contact_phone": "string or null",
  "tags": "string, comma separated",
  "notes": "string"
}

## CRITICAL RULES:
- Return ONLY the JSON object, no explanations or markdown
- All string values must be properly escaped
- Use null (not "null" or "") for missing values
- Tags should never be null, use empty string if no tags found
- Notes should never be null, provide at least a basic summary"""


# =============================================================================
# CORE FUNCTIONS
# =============================================================================

def extract_data(text: str, api_key: str) -> dict:
    """
    Extract structured job data from raw text using Groq API.
    
    This function sends the job description to the Llama-3-70b model
    with a carefully engineered system prompt that handles:
    - Multi-language detection and translation
    - Intelligent data inference
    - Tag generation
    - Summary creation
    
    Args:
        text: Raw job description text (any language)
        api_key: User's Groq API key
        
    Returns:
        Dictionary containing extracted job data
        
    Raises:
        Exception: If API call fails or response is invalid
    """
    # Initialize Groq client with user's API key
    client = Groq(api_key=api_key)
    
    # Make API call with JSON response format enforced
    # Using llama-3-70b-8192 for high intelligence and translation capabilities
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": f"Extract job information from this text:\n\n{text}"
            }
        ],
        model="llama-3-70b-8192",
        temperature=0.1,  # Low temperature for consistent, accurate extraction
        max_tokens=2000,
        response_format={"type": "json_object"}  # Enforce JSON output
    )
    
    # Parse the JSON response
    response_text = chat_completion.choices[0].message.content
    extracted_data = json.loads(response_text)
    
    # Ensure all required keys exist with defaults
    for key, default_value in DEFAULT_SCHEMA.items():
        if key not in extracted_data:
            extracted_data[key] = default_value
    
    return extracted_data


def convert_to_jobtrack_format(data: dict) -> dict:
    """
    Convert extracted data to JobTrack Pro Ultimate format.
    
    Transforms the extractor's schema to match JobTrack's localStorage format:
    - Renames fields (company_name -> company, etc.)
    - Converts tags string to array
    - Adds required fields (id, createdAt, updatedAt)
    - Wraps contact info in nested object
    
    Args:
        data: Extracted job data from AI
        
    Returns:
        Dictionary in JobTrack-compatible format
    """
    # Generate unique ID (matches JobTrack's ID format)
    job_id = str(int(time.time() * 1000))
    
    # Current timestamp in ISO format
    now = datetime.now().isoformat()
    
    # Convert tags from comma-separated string to array
    tags_str = data.get("tags", "")
    tags_array = [t.strip() for t in tags_str.split(",") if t.strip()] if tags_str else []
    
    # Build JobTrack-compatible job object
    jobtrack_job = {
        "id": job_id,
        "company": data.get("company_name") or "Unknown Company",
        "title": data.get("job_title") or "Unknown Position",
        "status": data.get("status", "Applied"),
        "priority": data.get("priority", "Medium"),
        "salary": data.get("salary") or "",
        "date": data.get("date_applied") or date.today().isoformat(),
        "deadline": data.get("deadline") or "",
        "followUp": data.get("follow_up_date") or "",
        "source": data.get("source") or "",
        "contact": {
            "name": data.get("contact_name") or "",
            "email": data.get("contact_email") or "",
            "phone": data.get("contact_phone") or ""
        },
        "tags": tags_array,
        "notes": data.get("notes") or "",
        "createdAt": now,
        "updatedAt": now
    }
    
    return jobtrack_job


def render_form(data: dict) -> dict:
    """
    Render an editable form for the extracted data.
    
    Creates a clean, organized form layout using Streamlit columns
    and form elements for user corrections.
    
    Args:
        data: Dictionary containing extracted job data
        
    Returns:
        Dictionary with potentially modified data from form inputs
    """
    edited_data = {}
    
    with st.form("job_data_form"):
        st.subheader("📋 Extracted Job Data")
        st.caption("Review and edit the extracted information below:")
        
        # Section 1: Basic Information
        st.markdown("#### 🏢 Company & Position")
        col1, col2 = st.columns(2)
        
        with col1:
            edited_data["company_name"] = st.text_input(
                "Company Name",
                value=data.get("company_name") or "",
                placeholder="Enter company name..."
            ) or None
            
            edited_data["status"] = st.selectbox(
                "Application Status",
                options=STATUS_OPTIONS,
                index=STATUS_OPTIONS.index(data.get("status", "Applied"))
            )
            
        with col2:
            edited_data["job_title"] = st.text_input(
                "Job Title",
                value=data.get("job_title") or "",
                placeholder="Enter job title..."
            ) or None
            
            edited_data["priority"] = st.selectbox(
                "Priority",
                options=PRIORITY_OPTIONS,
                index=PRIORITY_OPTIONS.index(data.get("priority", "Medium"))
            )
        
        # Section 2: Salary & Dates
        st.markdown("#### 💰 Compensation & Timeline")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            edited_data["salary"] = st.text_input(
                "Salary",
                value=data.get("salary") or "",
                placeholder="e.g., €50,000/year"
            ) or None
            
        with col2:
            # Parse date string to date object for date_input
            date_applied_val = None
            if data.get("date_applied"):
                try:
                    date_applied_val = date.fromisoformat(data["date_applied"])
                except ValueError:
                    pass
            
            date_applied_input = st.date_input(
                "Date Applied",
                value=date_applied_val
            )
            edited_data["date_applied"] = date_applied_input.isoformat() if date_applied_input else None
            
        with col3:
            deadline_val = None
            if data.get("deadline"):
                try:
                    deadline_val = date.fromisoformat(data["deadline"])
                except ValueError:
                    pass
                    
            deadline_input = st.date_input(
                "Application Deadline",
                value=deadline_val
            )
            edited_data["deadline"] = deadline_input.isoformat() if deadline_input else None
            
        with col4:
            follow_up_val = None
            if data.get("follow_up_date"):
                try:
                    follow_up_val = date.fromisoformat(data["follow_up_date"])
                except ValueError:
                    pass
                    
            follow_up_input = st.date_input(
                "Follow-up Date",
                value=follow_up_val
            )
            edited_data["follow_up_date"] = follow_up_input.isoformat() if follow_up_input else None
        
        # Section 3: Source & Contact
        st.markdown("#### 📞 Source & Contact Information")
        col1, col2 = st.columns(2)
        
        with col1:
            edited_data["source"] = st.text_input(
                "Job Source",
                value=data.get("source") or "",
                placeholder="e.g., LinkedIn, Indeed..."
            ) or None
            
            edited_data["contact_name"] = st.text_input(
                "Contact Name",
                value=data.get("contact_name") or "",
                placeholder="Recruiter/HR name..."
            ) or None
            
        with col2:
            edited_data["contact_email"] = st.text_input(
                "Contact Email",
                value=data.get("contact_email") or "",
                placeholder="email@company.com"
            ) or None
            
            edited_data["contact_phone"] = st.text_input(
                "Contact Phone",
                value=data.get("contact_phone") or "",
                placeholder="+1 234 567 8900"
            ) or None
        
        # Section 4: Tags & Notes
        st.markdown("#### 🏷️ Tags & Notes")
        
        edited_data["tags"] = st.text_input(
            "Tags (comma-separated)",
            value=data.get("tags") or "",
            placeholder="python, react, remote, full-time..."
        )
        
        edited_data["notes"] = st.text_area(
            "Notes",
            value=data.get("notes") or "",
            placeholder="Job summary and key details...",
            height=100
        )
        
        # Submit button
        submitted = st.form_submit_button(
            "💾 Save Changes",
            use_container_width=True,
            type="primary"
        )
        
        if submitted:
            st.session_state.extracted_data = edited_data
            st.success("✅ Changes saved successfully!")
    
    return edited_data


def copy_to_clipboard_button(data: dict) -> None:
    """
    Create a button to copy JSON data to clipboard using JavaScript.
    
    Uses Streamlit's components to inject JavaScript for clipboard access.
    
    Args:
        data: Dictionary to copy as JSON
    """
    json_str = json.dumps(data, indent=2, ensure_ascii=False)
    
    # Escape backticks for JavaScript template literal (must be done outside f-string)
    escaped_json = json_str.replace('`', r'\`').replace('${', r'\${')
    
    # JavaScript to copy to clipboard
    copy_js = f"""
    <script>
    function copyToClipboard() {{
        const text = `{escaped_json}`;
        navigator.clipboard.writeText(text).then(function() {{
            alert('✅ Copied to clipboard!');
        }}, function(err) {{
            alert('❌ Failed to copy: ' + err);
        }});
    }}
    </script>
    <button onclick="copyToClipboard()" style="
        background-color: #4CAF50;
        color: white;
        padding: 10px 20px;
        border: none;
        border-radius: 5px;
        cursor: pointer;
        font-size: 14px;
        width: 100%;
    ">📋 Copy to Clipboard</button>
    """
    
    st.components.v1.html(copy_js, height=50)


# =============================================================================
# MAIN APPLICATION
# =============================================================================

def main() -> None:
    """
    Main application entry point.
    
    Sets up the Streamlit UI with:
    - Sidebar for API key configuration
    - Main area for job description input
    - Extraction button and results display
    - Editable form for corrections
    - Export options (JSON download, clipboard)
    """
    # Page configuration
    st.set_page_config(
        page_title="Job Description Extractor",
        page_icon="🎯",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .stTextArea textarea {
        font-family: 'Monaco', 'Consolas', monospace;
    }
    div[data-testid="stForm"] {
        border: 1px solid #e0e0e0;
        border-radius: 10px;
        padding: 20px;
        background-color: #fafafa;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize session state
    if "extracted_data" not in st.session_state:
        st.session_state.extracted_data = None
    if "api_key" not in st.session_state:
        # Load from environment variable if available
        st.session_state.api_key = os.getenv("GROQ_API_KEY", "")
    
    # =========================
    # SIDEBAR
    # =========================
    with st.sidebar:
        st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/0/04/ChatGPT_logo.svg/1024px-ChatGPT_logo.svg.png", width=50)
        st.title("⚙️ Configuration")
        
        st.markdown("---")
        
        # API Key input
        st.markdown("### 🔑 Groq API Key")
        api_key_input = st.text_input(
            "Enter your API key",
            type="password",
            value=st.session_state.api_key,
            placeholder="gsk_...",
            help="Get your free API key from [console.groq.com](https://console.groq.com)"
        )
        
        if api_key_input:
            st.session_state.api_key = api_key_input
            if os.getenv("GROQ_API_KEY"):
                st.success("✅ API Key loaded from .env")
            else:
                st.success("✅ API Key saved!")
        
        st.markdown("---")
        
        # Info section
        st.markdown("### ℹ️ About")
        st.markdown("""
        This tool uses **Groq's Llama-3-70b** model to intelligently extract 
        structured data from job descriptions.
        
        **Features:**
        - 🌍 Multi-language support
        - 🔄 Auto-translation to English
        - 🏷️ Automatic tag generation
        - 📝 Smart summarization
        - ✏️ Editable results
        """)
        
        st.markdown("---")
        st.caption("Made with ❤️ using Streamlit & Groq")
    
    # =========================
    # MAIN CONTENT
    # =========================
    st.markdown('<p class="main-header">🎯 Job Description Extractor</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Paste any job description and let AI extract structured data for your job tracker.</p>', unsafe_allow_html=True)
    
    # Job description input
    st.markdown("### 📄 Paste Job Description")
    job_text = st.text_area(
        "Job Description",
        height=250,
        placeholder="""Paste your job description here...

Example:
We are looking for a Senior Python Developer to join our team at TechCorp Inc.
Salary: €65,000 - €80,000 per year
Location: Remote (EU timezone)
Requirements: Python, Django, PostgreSQL, Docker, AWS
Contact: hr@techcorp.com
        """,
        label_visibility="collapsed"
    )
    
    # Extract button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        extract_button = st.button(
            "🚀 Extract Data",
            use_container_width=True,
            type="primary",
            disabled=not st.session_state.api_key or not job_text
        )
    
    # Show warning if missing requirements
    if not st.session_state.api_key:
        st.warning("⚠️ Please enter your Groq API key in the sidebar to continue.")
    elif not job_text:
        st.info("💡 Paste a job description above to get started.")
    
    # Process extraction
    if extract_button and st.session_state.api_key and job_text:
        with st.spinner("🔄 Analyzing job description with AI..."):
            try:
                # Call the extraction function
                extracted = extract_data(job_text, st.session_state.api_key)
                st.session_state.extracted_data = extracted
                st.success("✅ Data extracted successfully!")
                
            except json.JSONDecodeError as e:
                st.error(f"❌ Failed to parse AI response as JSON: {str(e)}")
                st.info("💡 Try again or simplify the job description.")
                
            except Exception as e:
                error_msg = str(e)
                if "invalid_api_key" in error_msg.lower() or "authentication" in error_msg.lower():
                    st.error("❌ Invalid API Key. Please check your Groq API key and try again.")
                elif "rate_limit" in error_msg.lower():
                    st.error("❌ Rate limit exceeded. Please wait a moment and try again.")
                elif "connection" in error_msg.lower() or "network" in error_msg.lower():
                    st.error("❌ Network error. Please check your internet connection.")
                else:
                    st.error(f"❌ An error occurred: {error_msg}")
    
    # Display form and export options if data exists
    if st.session_state.extracted_data:
        st.markdown("---")
        
        # Render editable form
        edited_data = render_form(st.session_state.extracted_data)
        
        # Export section
        st.markdown("---")
        st.markdown("### 📤 Export Options")
        
        # JobTrack Pro Ultimate Integration
        st.info("💡 **JobTrack Integration**: Use 'Export for JobTrack' to download a file you can import directly into JobTrack Pro Ultimate!")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Export for JobTrack Pro Ultimate
            jobtrack_data = convert_to_jobtrack_format(st.session_state.extracted_data)
            jobtrack_json = json.dumps([jobtrack_data], indent=2, ensure_ascii=False)  # Array format for import
            st.download_button(
                label="🚀 Export for JobTrack",
                data=jobtrack_json,
                file_name="jobtrack_import.json",
                mime="application/json",
                use_container_width=True,
                type="primary"
            )
        
        with col2:
            # Download raw JSON button
            json_str = json.dumps(
                st.session_state.extracted_data, 
                indent=2, 
                ensure_ascii=False
            )
            st.download_button(
                label="⬇️ Download Raw JSON",
                data=json_str,
                file_name="job_data.json",
                mime="application/json",
                use_container_width=True
            )
        
        col3, col4 = st.columns(2)
        
        with col3:
            # Copy to clipboard
            copy_to_clipboard_button(st.session_state.extracted_data)
        
        with col4:
            # Clear data button
            if st.button("🗑️ Clear Data", use_container_width=True):
                st.session_state.extracted_data = None
                st.rerun()
        
        # Show raw JSON preview
        with st.expander("👁️ View Raw JSON (Original Format)"):
            st.json(st.session_state.extracted_data)
        
        with st.expander("👁️ View JobTrack Format"):
            st.json(convert_to_jobtrack_format(st.session_state.extracted_data))


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    main()
