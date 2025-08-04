import streamlit as st
import requests
import pandas as pd
import json
from typing import Optional
import time
import io
from io import StringIO

# Configure the page
st.set_page_config(
    page_title="Excel Agent - AI Assistant",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# API Configuration
API_BASE_URL = "http://localhost:8000"

# Custom CSS for simple, clean color theme
st.markdown("""
<style>
    /* Import Google Font                                st.markdown("**👀 First Sheet Preview:**                                with st.expander("💻 View Code                with st.form(key="chat_input_form", clear_on_submit=True):
                    col_input, col_send = st.columns([4, 1])
                    
                    with col_input:
                        user_query = st.text_input(
                            "Ask a question about your data:",
                            placeholder="e.g., Which MR has the highest salary?",
                            label_visibility="collapsed"
                        )
                    
                    with col_send:
                        send_clicked = st.form_submit_button("💬 Send", type="primary", use_container_width=True)e):) */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Simple Color Palette */
    :root {
        --primary-color: #2563eb;
        --primary-light: #3b82f6;
        --primary-dark: #1d4ed8;
        --success-color: #059669;
        --warning-color: #d97706;
        --error-color: #dc2626;
        --gray-50: #f9fafb;
        --gray-100: #f3f4f6;
        --gray-200: #e5e7eb;
        --gray-300: #d1d5db;
        --gray-600: #4b5563;
        --gray-700: #374151;
        --gray-800: #1f2937;
        --white: #ffffff;
    }
    
    /* Global Styles */
    .main {
        padding-top: 1.5rem;
        background-color: var(--gray-50);
    }
    
    /* Custom font */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Header Styles */
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        color: var(--primary-color);
        text-align: center;
        margin-bottom: 1rem;
        line-height: 1.2;
    }
    
    .subtitle {
        text-align: center;
        color: var(--gray-600);
        font-size: 1.1rem;
        margin-bottom: 2.5rem;
        font-weight: 400;
    }
    
    /* Card Styles */
    .card {
        background: var(--white);
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
        border: 1px solid var(--gray-200);
        margin-bottom: 1.5rem;
        transition: all 0.2s ease;
    }
    
    .card:hover {
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .card-header {
        font-size: 1.25rem;
        font-weight: 600;
        color: var(--gray-800);
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Status Indicators */
    .status-online {
        background: var(--success-color);
        color: var(--white);
        padding: 0.75rem 1rem;
        border-radius: 8px;
        text-align: center;
        font-weight: 500;
        margin-bottom: 1rem;
    }
    
    .status-offline {
        background: var(--error-color);
        color: var(--white);
        padding: 0.75rem 1rem;
        border-radius: 8px;
        text-align: center;
        font-weight: 500;
        margin-bottom: 1rem;
    }
    
    /* Alert Boxes */
    .alert {
        padding: 0.75rem 1rem;
        border-radius: 8px;
        margin: 1rem 0;
        font-weight: 500;
        border-left: 4px solid;
    }
    
    .alert-success {
        background: #f0fdf4;
        border-left-color: var(--success-color);
        color: #166534;
    }
    
    .alert-error {
        background: #fef2f2;
        border-left-color: var(--error-color);
        color: #991b1b;
    }
    
    .alert-info {
        background: #eff6ff;
        border-left-color: var(--primary-color);
        color: #1e40af;
    }
    
    .alert-warning {
        background: #fffbeb;
        border-left-color: var(--warning-color);
        color: #92400e;
    }
    
    /* Progress Steps */
    .progress-step {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem;
        margin: 0.25rem 0;
        border-radius: 6px;
        font-weight: 500;
        font-size: 0.9rem;
    }
    
    .step-completed {
        background: #f0fdf4;
        color: var(--success-color);
    }
    
    .step-current {
        background: #eff6ff;
        color: var(--primary-color);
    }
    
    .step-pending {
        background: var(--gray-100);
        color: var(--gray-600);
    }
    
    /* Chat Interface */
    .chat-container {
        max-height: 400px;
        overflow-y: auto;
        padding: 1rem;
        background: var(--gray-50);
        border-radius: 8px;
        margin-bottom: 1rem;
        border: 1px solid var(--gray-200);
    }
    
    .chat-message {
        background: var(--white);
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 8px;
        border-left: 3px solid var(--primary-color);
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
    }
    
    .chat-response {
        background: #f0fdf4;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 8px;
        border-left: 3px solid var(--success-color);
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
    }
    
    /* Button Styles */
    .stButton > button {
        background: #10b981 !important;  /* Light green background */
        color: var(--white) !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 500 !important;
        transition: all 0.2s ease !important;
        border: 1px solid #10b981 !important;
        box-shadow: 0 2px 4px rgba(16, 185, 129, 0.2) !important;
    }
    
    .stButton > button:hover {
        background: #059669 !important;  /* Darker green on hover */
        border-color: #059669 !important;
        box-shadow: 0 4px 8px rgba(16, 185, 129, 0.3) !important;
        transform: translateY(-1px) !important;
    }
    
    .stButton > button:active {
        background: #047857 !important;
        transform: translateY(0) !important;
    }
    
    /* Upload Area */
    .uploadedFile {
        background: var(--gray-50);
        border: 2px dashed var(--gray-300);
        border-radius: 8px;
        padding: 1.5rem;
        text-align: center;
        transition: all 0.2s ease;
    }
    
    .uploadedFile:hover {
        border-color: var(--primary-color);
        background: #eff6ff;
    }
    
    /* Sidebar Styles */
    .css-1d391kg {
        background: var(--white);
        border-right: 1px solid var(--gray-200);
    }
    
    /* Hide Streamlit Footer */
    .css-14xtw13 {
        display: none;
    }
    
    /* Input Field Styling */
    .stTextInput > div > div > input {
        border-radius: 8px;
        border: 1px solid var(--gray-300);
    }
    
    .stTextInput > div > div > input:focus {
        border-color: var(--primary-color);
        box-shadow: 0 0 0 1px var(--primary-color);
    }
    
    /* Expander Styling */
    .streamlit-expanderHeader {
        background-color: var(--gray-50);
        border-radius: 6px;
        border: 1px solid var(--gray-200);
    }
    
    .streamlit-expanderContent {
        background-color: var(--white);
        border-radius: 0 0 6px 6px;
        padding: 1rem;
    }
    
    /* Data Table Styling */
    .dataframe {
        border-radius: 8px;
        overflow: hidden;
        border: 1px solid var(--gray-200);
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2.5rem;
        }
        
        .card {
            padding: 1rem;
        }
    }
</style>
""", unsafe_allow_html=True)

def check_api_status():
    """Check if the API is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/status", timeout=5)
        return response.status_code == 200
    except:
        return False

def upload_excel_file(file):
    """Upload Excel file to the API"""
    try:
        files = {"file": (file.name, file.getvalue(), "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")}
        response = requests.post(f"{API_BASE_URL}/upload_excel", files=files)
        return response.json() if response.status_code == 200 else None, response.status_code
    except Exception as e:
        return None, str(e)

def check_dataframes():
    """Check if dataframes are loaded"""
    try:
        response = requests.get(f"{API_BASE_URL}/check_dataframes")
        return response.json() if response.status_code == 200 else None, response.status_code
    except Exception as e:
        return None, str(e)

def start_chat():
    """Start chat session with the agent"""
    try:
        response = requests.post(f"{API_BASE_URL}/start_chat")
        return response.json() if response.status_code == 200 else None, response.status_code
    except Exception as e:
        return None, str(e)

def run_query(query: str):
    """Run a query through the agent"""
    try:
        response = requests.post(f"{API_BASE_URL}/run_query", params={"query": query})
        return response.json() if response.status_code == 200 else None, response.status_code
    except Exception as e:
        return None, str(e)

def get_dataframe_context():
    """Get the current dataframe context from the API"""
    try:
        response = requests.get(f"{API_BASE_URL}/get_dataframe_context")
        return response.json() if response.status_code == 200 else None, response.status_code
    except Exception as e:
        return None, str(e)

def create_excel_download(data_json):
    """Convert JSON data to Excel format for download"""
    try:
        # Convert JSON string to DataFrame if it's a string
        if isinstance(data_json, str):
            df = pd.read_json(data_json)
        elif isinstance(data_json, list):
            df = pd.DataFrame(data_json)
        else:
            df = pd.DataFrame(data_json)
        
        # Ensure we have some data
        if df.empty:
            st.warning("No data available to download")
            return None
        
        # Create Excel file in memory
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='DataContext', index=False)
        
        output.seek(0)
        return output.getvalue()
    except Exception as e:
        st.error(f"Error creating Excel file: {str(e)}")
        return None

def main():
    # Header
    st.markdown('<h1 class="main-header">📊 Excel Agent</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Intelligent AI Assistant for Excel Data Analysis</p>', unsafe_allow_html=True)

    # Progress Tracker
    st.markdown("### 📋 Progress Tracker")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.session_state.get('file_uploaded', False):
            st.markdown('<div class="progress-step step-completed">✅ File Uploaded</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="progress-step step-current">📁 Upload File</div>', unsafe_allow_html=True)
    
    with col2:
        if st.session_state.get('data_verified', False):
            st.markdown('<div class="progress-step step-completed">✅ Data Verified</div>', unsafe_allow_html=True)
        elif st.session_state.get('file_uploaded', False):
            st.markdown('<div class="progress-step step-current">🔍 Verify Data</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="progress-step step-pending">🔍 Verify Data</div>', unsafe_allow_html=True)
    
    with col3:
        if st.session_state.get('chat_started', False):
            st.markdown('<div class="progress-step step-completed">✅ Chat Started</div>', unsafe_allow_html=True)
        elif st.session_state.get('data_verified', False):
            st.markdown('<div class="progress-step step-current">🤖 Start Chat</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="progress-step step-pending">🤖 Start Chat</div>', unsafe_allow_html=True)
    
    with col4:
        if st.session_state.get('chat_started', False):
            st.markdown('<div class="progress-step step-current">💬 Ask Questions</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="progress-step step-pending">💬 Ask Questions</div>', unsafe_allow_html=True)

    st.markdown("---")

    # Main content in two columns
    col_left, col_right = st.columns([1, 1], gap="large")

    with col_left:
        # File Upload Card
        st.markdown("""
        <div class="card">
            <div class="card-header">📁 File Upload</div>
        """, unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader(
            "Drop your Excel file here or click to browse",
            type=['xlsx', 'xls'],
            help="Upload your Excel file containing data for analysis",
            label_visibility="collapsed"
        )

        if uploaded_file is not None:
            st.markdown(f'<div class="alert alert-info">📄 Selected: <strong>{uploaded_file.name}</strong></div>', unsafe_allow_html=True)
            
            if st.button("🚀 Upload and Process", type="primary", use_container_width=True):
                with st.spinner("Processing your Excel file..."):
                    result, status = upload_excel_file(uploaded_file)
                    
                    if status == 200 and result:
                        st.markdown('<div class="alert alert-success">✅ File uploaded successfully!</div>', unsafe_allow_html=True)
                        st.session_state.file_uploaded = True
                        st.rerun()
                    else:
                        st.markdown(f'<div class="alert alert-error">❌ Upload failed: {result if result else status}</div>', unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        # Data Verification Card
        if st.session_state.get('file_uploaded', False):
            st.markdown("""
            <div class="card">
                <div class="card-header">🔍 Data Verification</div>
            """, unsafe_allow_html=True)
            
            # Check if data is already verified and show persistent results
            if st.session_state.get('data_verified', False) and st.session_state.get('verification_result'):
                result = st.session_state.verification_result
                st.markdown('<div class="alert alert-success">✅ Data verified successfully!</div>', unsafe_allow_html=True)
                
                # Display total sheets count
                if 'total_sheets' in result:
                    st.markdown(f"**📊 Total Sheets Found:** {result['total_sheets']}")
                
                # Display sheet information
                if 'sheet_info' in result and result['sheet_info']:
                    st.markdown("**📋 Sheet Details:**")
                    for i, sheet in enumerate(result['sheet_info']):
                        st.markdown(f"- **Sheet {i+1}**: {sheet['shape']['rows']} rows × {sheet['shape']['columns']} columns")
                
                # Display dataframe preview
                if 'dataframe_head' in result:
                    try:
                        df_json = pd.read_json(StringIO(result['dataframe_head']))
                        st.markdown("**👀 First Sheet Preview:**")
                        st.dataframe(df_json, use_container_width=True, hide_index=True)
                    except Exception as e:
                        st.error(f"Error displaying preview: {str(e)}")
                
                # Add option to re-verify
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.markdown('<div class="alert alert-info">💡 Data is verified and ready for analysis!</div>', unsafe_allow_html=True)
                with col2:
                    if st.button("🔄 Re-verify", use_container_width=True):
                        st.session_state.data_verified = False
                        st.session_state.verification_result = None
                        st.rerun()
            
            elif st.button("📊 Verify Loaded Data", use_container_width=True):
                with st.spinner("Checking loaded data..."):
                    try:
                        result, status = check_dataframes()
                        
                        # Debug information (can be removed later)
                        with st.expander("🔍 Debug Info", expanded=False):
                            st.write(f"- Status Code: {status}")
                            st.write(f"- Result Type: {type(result)}")
                            if result and isinstance(result, dict):
                                st.write(f"- Result Keys: {list(result.keys())}")
                        
                        if status == 200 and result:
                            # Store verification result in session state for persistence
                            st.session_state.verification_result = result
                            st.session_state.data_verified = True
                            st.rerun()  # Only rerun to show the persistent results
                        else:
                            st.markdown(f'<div class="alert alert-error">❌ Verification failed: {result if result else status}</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.markdown(f'<div class="alert alert-error">❌ Error checking data: {str(e)}</div>', unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)

        # Download Excel Card
        if st.session_state.get('data_verified', False):
            st.markdown("""
            <div class="card">
                <div class="card-header">📥 Download Data</div>
            """, unsafe_allow_html=True)
            
            st.markdown('<div class="alert alert-info">💾 Download the current dataframe context as an Excel file</div>', unsafe_allow_html=True)
            
            # Simple one-click download
            @st.cache_data
            def fetch_and_prepare_excel():
                try:
                    result, status = get_dataframe_context()
                    if status == 200 and result:
                        return create_excel_download(result)
                    return None
                except:
                    return None
            
            if st.button("📊 Download Excel File", use_container_width=True):
                with st.spinner("Preparing Excel file for download..."):
                    excel_data = fetch_and_prepare_excel()
                    
                    if excel_data:
                        st.download_button(
                            label="💾 Click to Download Excel",
                            data=excel_data,
                            file_name="dataframe_context.xlsx",
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                            use_container_width=True
                        )
                        st.markdown('<div class="alert alert-success">✅ Excel file ready for download!</div>', unsafe_allow_html=True)
                    else:
                        st.markdown('<div class="alert alert-error">❌ Failed to prepare Excel file. Please make sure the agent has processed some data.</div>', unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        # AI Assistant Card
        st.markdown("""
        <div class="card">
            <div class="card-header">🤖 AI Assistant</div>
        """, unsafe_allow_html=True)
        
        if st.session_state.get('data_verified', False):
            # Start chat session
            if not st.session_state.get('chat_started', False):
                st.markdown('<div class="alert alert-info">🎯 Ready to start your AI chat session!</div>', unsafe_allow_html=True)
                if st.button("🚀 Initialize AI Agent", type="primary", use_container_width=True):
                    with st.spinner("Initializing AI agent..."):
                        result, status = start_chat()
                        
                        if status == 200 and result:
                            st.markdown('<div class="alert alert-success">✅ AI Agent ready!</div>', unsafe_allow_html=True)
                            st.session_state.chat_started = True
                            st.session_state.messages = []
                            st.rerun()
                        else:
                            st.markdown(f'<div class="alert alert-error">❌ Failed to start chat: {result if result else status}</div>', unsafe_allow_html=True)
            
            # Chat interface
            if st.session_state.get('chat_started', False):
                # Initialize chat history
                if "messages" not in st.session_state:
                    st.session_state.messages = []

                # Display chat history
                if st.session_state.messages:
                    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
                    for i, message in enumerate(st.session_state.messages):
                        if message["role"] == "user":
                            st.markdown(f"""
                            <div class="chat-message">
                                <strong>🧑 You:</strong> {message["content"]}
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            # Handle different response formats
                            if isinstance(message["content"], dict):
                                # Structured response with result, reasoning, code
                                result_text = message["content"].get("result", "No result available")
                                reasoning_text = message["content"].get("reasoning", "No reasoning available") 
                                code_text = message["content"].get("code", "No code available")
                                
                                st.markdown(f"""
                                <div class="chat-response">
                                    <strong>🤖 AI Assistant:</strong><br/>
                                    <div style="font-size: 1.1em; font-weight: 500; margin: 0.5rem 0; padding: 1rem; background: #f8fafc; border-radius: 8px;">
                                        {result_text}
                                    </div>
                                </div>
                                """, unsafe_allow_html=True)
                                
                                # Collapsible sections for reasoning and code
                                col1, col2 = st.columns(2)
                                
                                with col1:
                                    with st.expander("🧠 View Reasoning", expanded=False):
                                        st.markdown(reasoning_text)
                                
                                with col2:
                                    with st.expander("💻 View Code", expanded=False):
                                        st.code(code_text, language="python")
                            else:
                                # Simple string response
                                st.markdown(f"""
                                <div class="chat-response">
                                    <strong>🤖 AI Assistant:</strong><br/>
                                    <div style="font-size: 1.1em; font-weight: 500; margin: 0.5rem 0; padding: 1rem; background: #f8fafc; border-radius: 8px;">
                                        {message["content"]}
                                    </div>
                                </div>
                                """, unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="alert alert-info">💬 Start a conversation with your AI assistant!</div>', unsafe_allow_html=True)

                # Chat input section
                st.markdown("---")
                st.markdown('<div style="margin-bottom: 0.5rem; color: #6b7280; font-size: 0.9rem;">💡 <strong>Tip:</strong> Type your question and press Enter to send</div>', unsafe_allow_html=True)
                
                with st.form(key=f"chat_form_{len(st.session_state.messages)}", clear_on_submit=True):
                    col_input, col_send, col_clear = st.columns([6, 2, 1])
                    
                    with col_input:
                        user_query = st.text_input(
                            "Ask a question about your data:",
                            placeholder="e.g., Which MR has the highest salary? (Press Enter to send)",
                            key=f"query_input_{len(st.session_state.messages)}",
                            label_visibility="collapsed"
                        )
                    
                    with col_send:
                        send_clicked = st.form_submit_button("💬 Send", type="primary", use_container_width=True)
                    
                    with col_clear:
                        clear_clicked = st.form_submit_button("�️ Clear", use_container_width=True)
                
                # Clear chat button outside the form
                col1, col2 = st.columns([3, 1])
                with col2:
                    if st.button("🗑️ Clear Chat", use_container_width=True):
                        st.session_state.messages = []
                        st.rerun()
                
                # Handle form submission
                if send_clicked and user_query and user_query.strip():
                    # Add user message to chat
                    st.session_state.messages.append({"role": "user", "content": user_query.strip()})
                    
                    with st.spinner("🤔 AI is analyzing your question..."):
                        try:
                            result, status = run_query(user_query.strip())
                            
                            if status == 200 and result:
                                # Add AI response to chat
                                st.session_state.messages.append({
                                    "role": "assistant", 
                                    "content": {
                                        "result": result.get("result", "No result available"),
                                        "reasoning": result.get("reasoning", "No reasoning provided"),
                                        "code": result.get("code", "No code generated")
                                    }
                                })
                                st.rerun()
                            else:
                                st.error(f"❌ Query failed: {result if result else f'HTTP {status}'}")
                                # Remove the user message if the query failed
                                if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
                                    st.session_state.messages.pop()
                        except Exception as e:
                            st.error(f"❌ Error processing query: {str(e)}")
                            # Remove the user message if there was an error
                            if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
                                st.session_state.messages.pop()

        else:
            st.markdown('<div class="alert alert-warning">⚠️ Please upload and verify your Excel file first to use the AI assistant.</div>', unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)

    # Example Questions Sidebar
    with st.sidebar:
        # API Status Check - Small and in sidebar
        st.markdown("### 🔧 System Status")
        api_status = check_api_status()
        if api_status:
            st.markdown('<div style="background: var(--success-color); color: white; padding: 0.5rem; border-radius: 6px; text-align: center; font-size: 0.85rem; margin-bottom: 1rem;">🟢 API Connected</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div style="background: var(--error-color); color: white; padding: 0.5rem; border-radius: 6px; text-align: center; font-size: 0.85rem; margin-bottom: 1rem;">🔴 API Disconnected</div>', unsafe_allow_html=True)
            st.error("Please start your FastAPI server on http://localhost:8000")
            st.stop()

        st.markdown("---")
        st.markdown("### 💡 Example Questions")
        example_questions = [
            "Which MR has the highest salary?",
            "Show me total sales by drug type",
            "Calculate average commission rates",
            "Find top 5 performing representatives",
            "What's the total revenue generated?",
            "Show me sales trends by region"
        ]
        
        for question in example_questions:
            if st.button(f"❓ {question}", key=f"example_{hash(question)}", use_container_width=True):
                if st.session_state.get('chat_started', False):
                    st.session_state.messages.append({"role": "user", "content": question})
                    with st.spinner("🤔 AI is analyzing..."):
                        try:
                            result, status = run_query(question)
                            if status == 200 and result:
                                st.session_state.messages.append({
                                    "role": "assistant",
                                    "content": {
                                        "result": result.get("result", "No result available"),
                                        "reasoning": result.get("reasoning", "No reasoning provided"),
                                        "code": result.get("code", "No code generated")
                                    }
                                })
                                st.rerun()
                            else:
                                st.error(f"❌ Query failed: {result if result else f'HTTP {status}'}")
                                # Remove the user message if the query failed
                                if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
                                    st.session_state.messages.pop()
                        except Exception as e:
                            st.error(f"❌ Error processing query: {str(e)}")
                            # Remove the user message if there was an error
                            if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
                                st.session_state.messages.pop()
                else:
                    st.warning("Please start the chat session first!")
        
        st.markdown("---")
        st.markdown("### ℹ️ Help & Tips")
        st.markdown("""
        **📝 How to use:**
        1. Upload your Excel file
        2. Verify the data is loaded
        3. Start the AI chat session
        4. Ask questions in natural language
        
        **💡 Tips:**
        - Be specific in your questions
        - Ask about calculations, trends, or comparisons
        - The AI can analyze multiple data points
        """)

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #6b7280; padding: 2rem; font-size: 0.9rem;">
        <p>📊 Excel Agent - Powered by AI | Built with ❤️ using Streamlit & FastAPI</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
