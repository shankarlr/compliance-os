"""
AUDIT-READY SENTINEL v3.0 - Crimson Edition
Premium Dark Red/Brown Compliance Platform
"""
import os
import sys
import json
import time
import hashlib
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
import streamlit as st
import pandas as pd
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.gap_analyzer import ComplianceGapAnalyzer, ControlStatus, GapSeverity
from core.rag_engine import ComplianceRAG, SimpleDocument

st.set_page_config(
    page_title="SENTINEL - Compliance OS",
    page_icon="⚔️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================
# CRIMSON DARK THEME CSS
# ============================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600&display=swap');
    
    :root {
        --bg-primary: #0a0808;
        --bg-secondary: #120e0e;
        --bg-tertiary: #1a1414;
        --bg-card: #1e1616;
        --bg-card-hover: #261c1c;
        --bg-input: #120e0e;
        
        --accent-primary: #c9463d;
        --accent-secondary: #e8a87c;
        --accent-tertiary: #d4a574;
        --accent-brown: #8b5e3c;
        --accent-gold: #d4a853;
        --accent-warning: #e8a87c;
        --accent-danger: #c9463d;
        --accent-success: #7fb069;
        
        --text-primary: #f5e6d3;
        --text-secondary: #b8a08a;
        --text-muted: #7a6655;
        --text-dim: #5a4a3a;
        
        --border-primary: #2a1f1f;
        --border-hover: #3d2d2d;
        --border-accent: rgba(201, 70, 61, 0.4);
        
        --gradient-primary: linear-gradient(135deg, #c9463d 0%, #a03030 100%);
        --gradient-secondary: linear-gradient(135deg, #e8a87c 0%, #d4a574 100%);
        --gradient-card: linear-gradient(135deg, #1e1616 0%, #161010 100%);
        --gradient-brown: linear-gradient(135deg, #8b5e3c 0%, #6b4530 100%);
        --gradient-glass: linear-gradient(135deg, rgba(255,255,255,0.04) 0%, rgba(255,255,255,0) 100%);
        --gradient-gold: linear-gradient(135deg, #d4a853 0%, #b8923e 100%);
        
        --shadow-glow: 0 0 25px rgba(201, 70, 61, 0.2);
        --shadow-glow-gold: 0 0 25px rgba(212, 168, 83, 0.15);
        --shadow-lg: 0 10px 30px rgba(0,0,0,0.5);
    }
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        box-sizing: border-box;
    }
    
    .stApp {
        background: var(--bg-primary);
        background-image: 
            radial-gradient(ellipse at 10% 10%, rgba(201,70,61,0.04) 0%, transparent 40%),
            radial-gradient(ellipse at 90% 90%, rgba(139,94,60,0.05) 0%, transparent 40%),
            radial-gradient(ellipse at 50% 50%, rgba(212,168,83,0.02) 0%, transparent 50%);
    }
    
    #MainMenu, footer, header, .stDeployButton { visibility: hidden !important; }
    
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: var(--bg-secondary); }
    ::-webkit-scrollbar-thumb { background: var(--border-primary); border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: var(--accent-primary); }
    
    /* HEADER */
    .main-header {
        background: var(--gradient-card);
        border: 1px solid var(--border-primary);
        border-radius: 20px;
        padding: 2.5rem 3rem;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
    }
    .main-header::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 3px;
        background: linear-gradient(90deg, var(--accent-primary), var(--accent-gold), var(--accent-brown), var(--accent-primary));
        background-size: 200% 100%;
        animation: gradientShift 4s linear infinite;
    }
    .main-header::after {
        content: '';
        position: absolute;
        top: -50%; left: -50%;
        width: 200%; height: 200%;
        background: radial-gradient(circle, rgba(201,70,61,0.03) 0%, transparent 50%);
        animation: rotate 25s linear infinite;
    }
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        100% { background-position: 200% 50%; }
    }
    @keyframes rotate {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    .logo-title {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 50%, var(--accent-gold) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        letter-spacing: -0.02em;
        position: relative;
        z-index: 1;
    }
    .logo-subtitle {
        font-size: 0.95rem;
        color: var(--text-muted);
        font-weight: 400;
        margin-top: 0.5rem;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        position: relative;
        z-index: 1;
    }
    
    /* CARDS */
    .premium-card {
        background: var(--gradient-card);
        border: 1px solid var(--border-primary);
        border-radius: 16px;
        padding: 1.5rem;
        position: relative;
        overflow: hidden;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .premium-card:hover {
        border-color: var(--border-hover);
        transform: translateY(-3px);
        box-shadow: var(--shadow-glow);
    }
    .premium-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0; bottom: 0;
        background: var(--gradient-glass);
        pointer-events: none;
    }
    
    /* METRIC CARDS */
    .metric-card {
        background: var(--gradient-card);
        border: 1px solid var(--border-primary);
        border-radius: 14px;
        padding: 1.25rem;
        text-align: center;
        transition: all 0.3s ease;
    }
    .metric-card:hover {
        border-color: var(--accent-primary);
        transform: scale(1.02);
        box-shadow: var(--shadow-glow);
    }
    .metric-card-value {
        font-size: 2.2rem;
        font-weight: 800;
        font-family: 'JetBrains Mono', monospace;
    }
    .metric-card-label {
        font-size: 0.75rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-top: 0.5rem;
    }
    .metric-card-icon {
        font-size: 1.5rem;
        margin-bottom: 0.5rem;
    }
    
    /* SCORE */
    .score-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 2rem;
    }
    .score-ring {
        width: 200px;
        height: 200px;
        border-radius: 50%;
        position: relative;
        display: flex;
        align-items: center;
        justify-content: center;
        background: conic-gradient(var(--score-color, #c9463d) var(--score-percent, 0%), var(--border-primary) var(--score-percent, 0%));
        animation: scoreAppear 1s ease-out;
    }
    .score-ring::before {
        content: '';
        position: absolute;
        width: 170px; height: 170px;
        border-radius: 50%;
        background: var(--bg-card);
    }
    .score-ring::after {
        content: '';
        position: absolute;
        width: 180px; height: 180px;
        border-radius: 50%;
        border: 2px solid var(--border-primary);
    }
    @keyframes scoreAppear {
        from { transform: scale(0.8); opacity: 0; }
        to { transform: scale(1); opacity: 1; }
    }
    .score-value {
        position: relative;
        z-index: 1;
        font-size: 3rem;
        font-weight: 800;
        font-family: 'JetBrains Mono', monospace;
    }
    .score-label {
        font-size: 0.8rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-top: 0.25rem;
    }
    .score-status {
        font-size: 1.1rem;
        font-weight: 600;
        margin-top: 1rem;
        padding: 0.5rem 1.5rem;
        border-radius: 20px;
    }
    .status-ready { background: rgba(127,176,105,0.15); color: #7fb069; border: 1px solid rgba(127,176,105,0.3); }
    .status-progress { background: rgba(232,168,124,0.15); color: var(--accent-secondary); border: 1px solid rgba(232,168,124,0.3); }
    .status-critical { background: rgba(201,70,61,0.15); color: var(--accent-primary); border: 1px solid rgba(201,70,61,0.3); }
    
    /* BUTTONS */
    .stButton > button {
        background: var(--gradient-primary);
        color: #f5e6d3;
        font-weight: 700;
        font-size: 0.95rem;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 15px rgba(201, 70, 61, 0.3);
        width: 100%;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(201, 70, 61, 0.4);
    }
    .stButton > button:disabled {
        background: var(--bg-tertiary);
        color: var(--text-dim);
        box-shadow: none;
    }
    
    /* INPUTS */
    .stTextInput > div > div > input,
    .stSelectbox > div > div > select,
    .stTextArea > div > div > textarea {
        background: var(--bg-input) !important;
        border: 1px solid var(--border-primary) !important;
        border-radius: 10px !important;
        color: var(--text-primary) !important;
        padding: 0.75rem 1rem !important;
    }
    .stTextInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border-color: var(--accent-primary) !important;
        box-shadow: 0 0 0 3px rgba(201, 70, 61, 0.15) !important;
    }
    .stTextInput > label, .stSelectbox > label {
        color: var(--text-secondary) !important;
        font-weight: 500 !important;
    }
    
    /* FILE UPLOADER */
    .stFileUploader > div {
        background: var(--gradient-card) !important;
        border: 2px dashed var(--border-primary) !important;
        border-radius: 16px !important;
        padding: 2.5rem !important;
    }
    .stFileUploader > div:hover {
        border-color: var(--accent-primary) !important;
        background: rgba(201, 70, 61, 0.03) !important;
    }
    
    /* TABS */
    .stTabs [data-baseweb="tab-list"] {
        background: var(--bg-secondary) !important;
        border-radius: 12px !important;
        padding: 0.3rem !important;
        border: 1px solid var(--border-primary) !important;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px !important;
        color: var(--text-muted) !important;
        padding: 0.75rem 1.5rem !important;
    }
    .stTabs [aria-selected="true"] {
        background: var(--bg-card) !important;
        color: var(--accent-primary) !important;
        box-shadow: var(--shadow-glow) !important;
    }
    
    /* PROGRESS */
    .stProgress > div > div > div {
        background: var(--gradient-primary) !important;
    }
    .stProgress > div > div {
        background: var(--border-primary) !important;
        height: 8px !important;
    }
    
    /* DATAFRAME */
    .stDataFrame { border-radius: 12px !important; overflow: hidden !important; border: 1px solid var(--border-primary) !important; }
    .stDataFrame table { background: var(--bg-card) !important; }
    .stDataFrame th {
        background: var(--bg-tertiary) !important;
        color: var(--text-primary) !important;
        border-bottom: 2px solid var(--border-primary) !important;
    }
    .stDataFrame td {
        color: var(--text-secondary) !important;
        border-bottom: 1px solid var(--border-primary) !important;
    }
    .stDataFrame tr:hover td { background: var(--bg-card-hover) !important; }
    
    /* BADGES */
    .badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.35rem 0.85rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .badge-success { background: rgba(127,176,105,0.15); color: #7fb069; border: 1px solid rgba(127,176,105,0.3); }
    .badge-warning { background: rgba(232,168,124,0.15); color: var(--accent-secondary); border: 1px solid rgba(232,168,124,0.3); }
    .badge-danger { background: rgba(201,70,61,0.15); color: var(--accent-primary); border: 1px solid rgba(201,70,61,0.3); }
    .badge-info { background: rgba(212,168,83,0.15); color: var(--accent-gold); border: 1px solid rgba(212,168,83,0.3); }
    .badge-premium { background: linear-gradient(135deg, rgba(201,70,61,0.2) 0%, rgba(212,168,83,0.2) 100%); color: var(--accent-gold); border: 1px solid rgba(212,168,83,0.3); }
    
    /* ALERTS */
    .alert {
        padding: 1rem 1.25rem;
        border-radius: 12px;
        margin: 1rem 0;
        display: flex;
        align-items: flex-start;
        gap: 0.75rem;
        font-size: 0.9rem;
    }
    .alert-success { background: rgba(127,176,105,0.08); border: 1px solid rgba(127,176,105,0.2); color: #7fb069; }
    .alert-warning { background: rgba(232,168,124,0.08); border: 1px solid rgba(232,168,124,0.2); color: var(--accent-secondary); }
    .alert-danger { background: rgba(201,70,61,0.08); border: 1px solid rgba(201,70,61,0.2); color: var(--accent-primary); }
    .alert-info { background: rgba(212,168,83,0.08); border: 1px solid rgba(212,168,83,0.2); color: var(--accent-gold); }
    
    /* PRICING */
    .pricing-card {
        background: var(--gradient-card);
        border: 1px solid var(--border-primary);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        transition: all 0.4s ease;
        position: relative;
    }
    .pricing-card:hover {
        transform: translateY(-8px);
        box-shadow: var(--shadow-lg);
    }
    .pricing-card-popular {
        border-color: var(--accent-primary);
        box-shadow: 0 0 40px rgba(201,70,61,0.2);
    }
    .pricing-card-popular::before {
        content: 'MOST POPULAR';
        position: absolute;
        top: -1px; left: 50%;
        transform: translateX(-50%);
        background: var(--gradient-primary);
        color: #f5e6d3;
        padding: 0.35rem 1.5rem;
        border-radius: 0 0 10px 10px;
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.1em;
    }
    .pricing-name { font-size: 1.3rem; font-weight: 700; color: var(--text-primary); margin-bottom: 1rem; }
    .pricing-price { font-size: 3rem; font-weight: 800; color: var(--accent-primary); font-family: 'JetBrains Mono', monospace; }
    .pricing-price span { font-size: 1rem; color: var(--text-muted); font-weight: 400; }
    .pricing-features { list-style: none; padding: 0; margin: 1.5rem 0; text-align: left; }
    .pricing-features li { padding: 0.6rem 0; color: var(--text-secondary); display: flex; align-items: center; gap: 0.75rem; font-size: 0.9rem; }
    .pricing-features li::before { content: '✓'; color: var(--accent-primary); font-weight: bold; }
    
    /* SIDEBAR */
    section[data-testid="stSidebar"] {
        background: var(--bg-secondary) !important;
        border-right: 1px solid var(--border-primary) !important;
    }
    .sidebar-logo {
        text-align: center;
        padding: 1rem 0 1.5rem;
        border-bottom: 1px solid var(--border-primary);
        margin-bottom: 1.5rem;
    }
    .sidebar-plan-card {
        background: var(--bg-card);
        border: 1px solid var(--border-primary);
        border-radius: 12px;
        padding: 1rem;
        margin-top: 1rem;
    }
    
    /* FOOTER */
    .app-footer {
        text-align: center;
        padding: 2rem 1rem;
        color: var(--text-dim);
        font-size: 0.8rem;
        border-top: 1px solid var(--border-primary);
        margin-top: 3rem;
    }
    
    /* ANIMATIONS */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.6; }
    }
    .animate-fadein { animation: fadeIn 0.6s ease-out; }
    .animate-slidein { animation: slideIn 0.5s ease-out; }
    .animate-pulse { animation: pulse 2s infinite; }
    
    /* SECTION HEADERS */
    .section-header {
        display: flex;
        align-items: center;
        gap: 1rem;
        margin-bottom: 1.5rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid var(--border-primary);
    }
    .section-icon {
        width: 40px; height: 40px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
        background: rgba(201, 70, 61, 0.1);
    }
    .section-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: var(--text-primary);
    }
    .section-subtitle {
        font-size: 0.85rem;
        color: var(--text-muted);
    }
    
    /* RIPPLE EFFECT */
    .ripple {
        position: relative;
        overflow: hidden;
    }
    .ripple::after {
        content: '';
        position: absolute;
        top: 50%; left: 50%;
        width: 0; height: 0;
        background: rgba(255,255,255,0.1);
        border-radius: 50%;
        transform: translate(-50%, -50%);
        transition: width 0.6s, height 0.6s;
    }
    .ripple:active::after {
        width: 200px;
        height: 200px;
    }
</style>
""", unsafe_allow_html=True)


# ============================================
# SESSION STATE
# ============================================
def init_session_state():
    defaults = {
        'documents': [], 'analysis_results': None, 'current_page': 'dashboard',
        'user_plan': 'free', 'analyses_remaining': 5, 'is_premium': False,
        'groq_api_key': '', 'company_name': 'My Company', 'selected_standard': 'SOC2',
        'analysis_history': [], 'checkout_plan': None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_session_state()


PLANS = {
    'free': {'name': 'Starter', 'price': 0, 'period': 'forever', 'analyses': 5,
             'features': ['Basic compliance scan','SOC2, HIPAA, ISO27001','PDF/DOCX upload','Basic gap report','Email support']},
    'pro': {'name': 'Professional', 'price': 99, 'period': '/month', 'analyses': -1,
            'features': ['Unlimited scans','All standards','AI-powered analysis','Full remediation toolkit','Export PDF/JSON/CSV','Priority support','API access','Custom branding']},
    'enterprise': {'name': 'Enterprise', 'price': 499, 'period': '/month', 'analyses': -1,
                   'features': ['Everything in Pro','Custom frameworks','Continuous monitoring','Dedicated manager','Custom integrations','SLA guarantee','On-premise option','White-label reports']},
}


def load_document(uploaded_file) -> Dict:
    content = ""
    try:
        if uploaded_file.type in ["text/plain", "text/markdown"]:
            content = uploaded_file.read().decode('utf-8')
        elif "pdf" in uploaded_file.type:
            import tempfile
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp:
                tmp.write(uploaded_file.read())
                tmp_path = tmp.name
            from core.rag_engine import ComplianceRAG
            rag = ComplianceRAG()
            docs = rag._load_pdf(tmp_path)
            content = "\n".join([d.page_content for d in docs])
            os.unlink(tmp_path)
        elif "wordprocessingml" in uploaded_file.type:
            import tempfile
            with tempfile.NamedTemporaryFile(delete=False, suffix='.docx') as tmp:
                tmp.write(uploaded_file.read())
                tmp_path = tmp.name
            from core.rag_engine import ComplianceRAG
            rag = ComplianceRAG()
            docs = rag._load_docx(tmp_path)
            content = "\n".join([d.page_content for d in docs])
            os.unlink(tmp_path)
        else:
            content = uploaded_file.read().decode('utf-8', errors='ignore')
    except Exception as e:
        content = f"Error: {str(e)}"
    return {"source": uploaded_file.name, "content": content, "size": uploaded_file.size,
            "type": uploaded_file.type, "uploaded_at": datetime.now().isoformat()}


def score_color(score):
    if score >= 80: return "#7fb069"
    elif score >= 60: return "#e8a87c"
    elif score >= 40: return "#d4a853"
    else: return "#c9463d"

def score_status(score):
    if score >= 80: return ("Audit Ready", "status-ready")
    elif score >= 60: return ("In Progress", "status-progress")
    elif score >= 40: return ("Needs Work", "status-progress")
    else: return ("Critical", "status-critical")


def render_header():
    st.markdown("""
    <div class="main-header animate-fadein">
        <div class="logo-title">⚔️ AUDIT-READY SENTINEL</div>
        <div class="logo-subtitle">Premium Compliance Gap Analysis Platform</div>
    </div>
    """, unsafe_allow_html=True)


def render_section_header(icon, title, subtitle=""):
    st.markdown(f"""
    <div class="section-header">
        <div class="section-icon">{icon}</div>
        <div>
            <div class="section-title">{title}</div>
            <div class="section-subtitle">{subtitle}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_metric_card(label, value, icon, color="red"):
    colors = {"red": "var(--accent-primary)", "gold": "var(--accent-gold)", "brown": "var(--accent-brown)",
              "orange": "var(--accent-secondary)", "green": "var(--accent-success)"}
    st.markdown(f"""
    <div class="metric-card animate-fadein">
        <div class="metric-card-icon">{icon}</div>
        <div class="metric-card-value" style="color: {colors.get(color, colors['red'])};">{value}</div>
        <div class="metric-card-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)


def render_score_display(score):
    color = score_color(score)
    status_text, status_class = score_status(score)
    st.markdown(f"""
    <div class="score-container animate-fadein">
        <div class="score-ring" style="--score-percent: {score}%; --score-color: {color};">
            <div class="score-value" style="color: {color};">{score:.0f}%</div>
        </div>
        <div class="score-label">Compliance Readiness</div>
        <div class="score-status {status_class}">{status_text}</div>
    </div>
    """, unsafe_allow_html=True)


def render_alert(message, alert_type="info"):
    icons = {"success": "✅", "warning": "⚠️", "danger": "❌", "info": "ℹ️"}
    st.markdown(f"""
    <div class="alert alert-{alert_type}">
        <span style="font-size: 1.1rem;">{icons.get(alert_type, 'ℹ️')}</span>
        <span>{message}</span>
    </div>
    """, unsafe_allow_html=True)


def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div class="sidebar-logo">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">⚔️</div>
            <div style="font-weight: 700; color: #c9463d; font-size: 1.3rem;">SENTINEL</div>
            <div style="font-size: 0.7rem; color: #7a6655; text-transform: uppercase; letter-spacing: 0.1em;">Compliance OS</div>
        </div>
        """, unsafe_allow_html=True)
        
        for page_id, icon, name in [
            ("dashboard", "📊", "Dashboard"), ("analysis", "🔍", "New Analysis"),
            ("reports", "📄", "Reports"), ("pricing", "💳", "Pricing"), ("settings", "⚙️", "Settings"),
        ]:
            if st.button(f"{icon}  {name}", key=f"nav_{page_id}", use_container_width=True):
                st.session_state['current_page'] = page_id
                st.rerun()
        
        st.markdown("---")
        plan = PLANS.get(st.session_state['user_plan'], PLANS['free'])
        analyses_text = "Unlimited" if plan['analyses'] == -1 else f"{st.session_state['analyses_remaining']} left"
        st.markdown(f"""
        <div class="sidebar-plan-card">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <span style="color: #7a6655; font-size: 0.75rem; text-transform: uppercase;">Plan</span>
                <span class="badge {'badge-premium' if st.session_state['is_premium'] else 'badge-info'}">{plan['name']}</span>
            </div>
            <div style="margin-top: 0.75rem; color: #b8a08a; font-size: 0.85rem;">📊 Analyses: {analyses_text}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("### 🔑 API Key")
        groq_key = st.text_input("Groq API Key", type="password", placeholder="gsk_...",
                                  help="Free at console.groq.com", label_visibility="collapsed")
        if groq_key:
            st.session_state['groq_api_key'] = groq_key


def render_dashboard():
    render_header()
    st.markdown("### 📊 Dashboard Overview")
    
    c1, c2, c3, c4 = st.columns(4)
    with c1: render_metric_card("Documents", str(len(st.session_state['documents'])), "📄", "brown")
    with c2: render_metric_card("Analyses", str(len(st.session_state['analysis_history'])), "🔍", "gold")
    with c3:
        score = st.session_state['analysis_results'].overall_score if st.session_state['analysis_results'] else 0
        render_metric_card("Score", f"{score:.0f}%" if score > 0 else "N/A", "🎯", "green" if score >= 70 else "orange")
    with c4: render_metric_card("Plan", st.session_state['user_plan'].upper(), "💎", "red")
    
    st.markdown("---")
    render_section_header("🕐", "Recent Activity", "Your latest compliance analyses")
    
    history = st.session_state['analysis_history']
    if history:
        for item in reversed(history[-5:]):
            score = item.get('score', 0)
            badge_class = "badge-success" if score >= 70 else "badge-warning" if score >= 40 else "badge-danger"
            st.markdown(f"""
            <div class="premium-card" style="margin-bottom: 0.75rem; padding: 1rem 1.5rem;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <div style="font-weight: 600; font-size: 1rem; color: var(--text-primary);">{item.get('company', 'Unknown')}</div>
                        <div style="color: var(--text-muted); font-size: 0.85rem;">{item.get('standard', 'N/A')} • {item.get('date', 'Unknown')}</div>
                    </div>
                    <span class="badge {badge_class}">{score:.0f}%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        render_alert("No analyses yet. Start your first compliance scan!", "info")
        if st.button("🚀 Start First Analysis"):
            st.session_state['current_page'] = 'analysis'
            st.rerun()


def render_analysis():
    render_header()
    render_section_header("🔍", "New Compliance Analysis", "Upload documents and run automated gap analysis")
    
    st.markdown("#### ⚙️ Configuration")
    c1, c2 = st.columns(2)
    with c1:
        company = st.text_input("Company Name", value=st.session_state['company_name'], placeholder="Enter your company name")
        st.session_state['company_name'] = company
    with c2:
        standard = st.selectbox("Compliance Standard", ["SOC2", "HIPAA", "ISO27001"],
                                index=["SOC2", "HIPAA", "ISO27001"].index(st.session_state['selected_standard']))
        st.session_state['selected_standard'] = standard
    
    st.markdown("---")
    st.markdown("#### 📁 Upload Documents")
    
    uploaded_files = st.file_uploader("Drag & drop compliance documents", type=["pdf", "docx", "txt", "md"],
                                       accept_multiple_files=True, help="Upload policies, procedures, evidence")
    
    if uploaded_files:
        for f in uploaded_files:
            if f.name not in [d['source'] for d in st.session_state['documents']]:
                st.session_state['documents'].append(load_document(f))
        render_alert(f"✅ {len(st.session_state['documents'])} documents loaded", "success")
    
    if st.session_state['documents']:
        with st.expander(f"📄 View {len(st.session_state['documents'])} Loaded Documents"):
            for doc in st.session_state['documents']:
                st.markdown(f"**{doc['source']}** — `{doc.get('size', 0)/1024:.1f} KB`")
    
    st.markdown("---")
    st.markdown("#### 🚀 Run Analysis")
    
    can_analyze = len(st.session_state['documents']) > 0
    if not can_analyze:
        render_alert("Upload at least one document to analyze", "warning")
    
    c1, c2 = st.columns([3, 1])
    with c1:
        if st.button("🚀 Run Compliance Analysis", type="primary", disabled=not can_analyze):
            if st.session_state['analyses_remaining'] == 0 and not st.session_state['is_premium']:
                render_alert("Analysis limit reached. Upgrade to continue!", "danger")
                st.session_state['current_page'] = 'pricing'
                st.rerun()
                return
            
            progress = st.progress(0)
            status = st.empty()
            
            status.text("⚙️ Loading analyzer..."); progress.progress(25); time.sleep(0.5)
            analyzer = ComplianceGapAnalyzer(groq_api_key=st.session_state.get('groq_api_key'))
            
            status.text("🔍 Analyzing documents..."); progress.progress(50); time.sleep(0.5)
            results = analyzer.analyze_documents(
                documents=st.session_state['documents'],
                company_name=company or "My Company",
                standard=standard
            )
            
            status.text("📄 Generating reports..."); progress.progress(75); time.sleep(0.5)
            
            st.session_state['analysis_results'] = results
            st.session_state['analysis_history'].append({
                'company': company or "My Company", 'standard': standard,
                'score': results.overall_score, 'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
                'gaps': results.gap_controls, 'passed': results.passed_controls
            })
            if st.session_state['analyses_remaining'] > 0:
                st.session_state['analyses_remaining'] -= 1
            
            status.text("✅ Complete!"); progress.progress(100); time.sleep(0.5)
            progress.empty(); status.empty()
            
            st.balloons()
            st.success("Analysis Complete! View results in Reports.")
            st.session_state['current_page'] = 'reports'
            st.rerun()
    
    with c2:
        if st.button("🗑️ Clear All", key="clear_docs"):
            st.session_state['documents'] = []
            st.rerun()


def render_reports():
    render_header()
    results = st.session_state.get('analysis_results')
    
    if not results:
        render_alert("No analysis results yet. Run a scan first!", "info")
        if st.button("🔍 Start Analysis"):
            st.session_state['current_page'] = 'analysis'
            st.rerun()
        return
    
    render_section_header("🛡️", "Executive Compliance Summary", f"{results.company_name} • {results.standard}")
    
    col_score, col_metrics = st.columns([1, 2])
    with col_score:
        render_score_display(results.overall_score)
    with col_metrics:
        m = st.columns(2)
        with m[0]:
            render_metric_card("Total Controls", str(results.total_controls), "📋", "brown")
            render_metric_card("Passed", str(results.passed_controls), "✅", "green")
        with m[1]:
            render_metric_card("Failed", str(results.failed_controls), "⚠️", "orange")
            render_metric_card("Gaps", str(results.gap_controls), "❌", "red")
    
    st.markdown("---")
    
    if results.top_risks:
        render_section_header("🚨", "Top Risks", "Highest priority failures")
        for i, risk in enumerate(results.top_risks[:3], 1):
            st.markdown(f"""
            <div class="premium-card" style="margin-bottom: 0.5rem; border-left: 3px solid #c9463d;">
                <div style="display: flex; align-items: center; gap: 1rem;">
                    <span style="color: #c9463d; font-weight: 800; font-size: 1.3rem;">#{i}</span>
                    <span style="color: var(--text-primary); font-weight: 500;">{risk}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    if results.audit_path:
        st.markdown("---")
        render_section_header("📍", "Audit Path", "Next steps to certification")
        for i, step in enumerate(results.audit_path[:3], 1):
            st.markdown(f"""
            <div class="premium-card" style="margin-bottom: 0.5rem;">
                <div style="display: flex; align-items: center; gap: 1rem;">
                    <span style="background: var(--gradient-primary); color: #f5e6d3;
                           width: 32px; height: 32px; border-radius: 50%; display: flex;
                           align-items: center; justify-content: center; font-weight: 700; font-size: 0.9rem;">{i}</span>
                    <span style="color: var(--text-primary);">{step}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    render_section_header("📋", "Detailed Control Mapping", "All controls analysis results")
    
    tab1, tab2, tab3 = st.tabs(["✅ Passed", "⚠️ Failed", "❌ Gaps"])
    
    with tab1:
        if results.passed_controls_list:
            data = [{"Control": c.control_id, "Name": c.control_name, "Evidence": ", ".join(c.evidence_found[:2]) if c.evidence_found else "Found"} for c in results.passed_controls_list]
            st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)
        else:
            render_alert("No passed controls", "warning")
    
    with tab2:
        if results.failed_controls_list:
            data = [{"Control": c.control_id, "Name": c.control_name, "Severity": c.severity.value if c.severity else "-"} for c in results.failed_controls_list]
            st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)
        else:
            render_alert("No failed controls", "success")
    
    with tab3:
        if results.gap_controls_list:
            data = [{"Control": c.control_id, "Name": c.control_name, "Severity": c.severity.value if c.severity else "CRITICAL"} for c in results.gap_controls_list]
            st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)
        else:
            render_alert("No critical gaps!", "success")
    
    if results.gap_controls_list:
        st.markdown("---")
        render_section_header("🛠️", "Remediation Toolkit", "Copy-paste policies for missing controls")
        for gap in results.gap_controls_list[:5]:
            with st.expander(f"❌ {gap.control_id}: {gap.control_name}"):
                if gap.severity:
                    badge = "badge-danger" if gap.severity.value == "CRITICAL" else "badge-warning"
                    st.markdown(f'<span class="badge {badge}">{gap.severity.value}</span>', unsafe_allow_html=True)
                if gap.gap_description:
                    st.markdown(f"**Gap:** {gap.gap_description}")
                if gap.remediation_policy:
                    st.markdown("**Copy-Paste Policy:**")
                    st.code(gap.remediation_policy[:500] + "..." if len(gap.remediation_policy) > 500 else gap.remediation_policy, language="text")
    
    st.markdown("---")
    render_section_header("📤", "Export Report", "Download your compliance report")
    
    c1, c2 = st.columns(2)
    with c1:
        analyzer = ComplianceGapAnalyzer()
        md_report = analyzer.generate_markdown_report(results)
        st.download_button("📄 Download Markdown Report", data=md_report,
                           file_name=f"compliance_report_{datetime.now().strftime('%Y%m%d')}.md",
                           mime="text/markdown", use_container_width=True)
    with c2:
        json_report = analyzer.generate_json_report(results)
        st.download_button("📊 Download JSON Report", data=json_report,
                           file_name=f"compliance_report_{datetime.now().strftime('%Y%m%d')}.json",
                           mime="application/json", use_container_width=True)


def render_pricing():
    render_header()
    render_section_header("💎", "Upgrade Your Plan", "Unlock unlimited analyses and premium features")
    
    cols = st.columns(3)
    for idx, (plan_id, plan) in enumerate(PLANS.items()):
        with cols[idx]:
            is_popular = plan_id == 'pro'
            card_class = "pricing-card pricing-card-popular" if is_popular else "pricing-card"
            price_display = "Free" if plan['price'] == 0 else f"${plan['price']}"
            period_display = "" if plan['price'] == 0 else f"<span>{plan['period']}</span>"
            features_html = "".join([f"<li>{f}</li>" for f in plan['features']])
            
            st.markdown(f"""
            <div class="{card_class}">
                <div class="pricing-name">{plan['name']}</div>
                <div class="pricing-price">{price_display}{period_display}</div>
                <ul class="pricing-features">{features_html}</ul>
            </div>
            """, unsafe_allow_html=True)
            
            if plan_id == 'free':
                st.button("Current Plan", disabled=True, use_container_width=True, key=f"plan_{plan_id}")
            elif plan_id == 'pro':
                if st.button("🚀 Upgrade to Pro", type="primary", use_container_width=True, key=f"plan_{plan_id}"):
                    st.session_state['checkout_plan'] = 'pro'
            elif plan_id == 'enterprise':
                if st.button("💼 Contact Sales", use_container_width=True, key=f"plan_{plan_id}"):
                    st.session_state['checkout_plan'] = 'enterprise'
    
    if st.session_state.get('checkout_plan'):
        st.markdown("---")
        plan = PLANS[st.session_state['checkout_plan']]
        render_section_header("💳", f"Checkout — {plan['name']} Plan", "Enter payment details")
        
        cf, cs = st.columns([2, 1])
        with cf:
            st.text_input("Card Number", placeholder="4242 4242 4242 4242")
            c1, c2 = st.columns(2)
            with c1: st.text_input("Expiry", placeholder="MM/YY")
            with c2: st.text_input("CVC", placeholder="123", type="password")
            st.text_input("Cardholder Name", placeholder="John Doe")
            st.text_input("Email", placeholder="john@company.com")
            st.markdown("""
            <div style="background: var(--bg-card); padding: 1rem; border-radius: 10px; margin-top: 1rem; font-size: 0.8rem; color: var(--text-dim);">
                <strong style="color: var(--accent-gold);">Test Cards:</strong><br>
                ✅ 4242 4242 4242 4242 — Success<br>
                ❌ 4000 0000 0000 0002 — Decline
            </div>
            """, unsafe_allow_html=True)
        with cs:
            st.markdown(f"""
            <div class="premium-card">
                <div class="card-title" style="color: var(--text-primary);">{plan['name']} Plan</div>
                <div class="metric-card-value" style="margin: 1rem 0;">${plan['price']}<span style="font-size: 1rem; color: var(--text-dim);">{plan['period']}</span></div>
                <hr style="border-color: var(--border-primary);">
                <div style="display: flex; justify-content: space-between; margin-top: 1rem; font-weight: 700; color: var(--text-primary);">
                    <span>Total</span>
                    <span style="color: var(--accent-primary);">${plan['price']}.00</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("🚀 Complete Purchase", type="primary", use_container_width=True):
                with st.spinner("Processing..."):
                    time.sleep(2)
                    st.session_state['is_premium'] = True
                    st.session_state['user_plan'] = st.session_state['checkout_plan']
                    st.session_state['analyses_remaining'] = -1
                    st.session_state['checkout_plan'] = None
                st.balloons()
                st.success(f"Welcome to {plan['name']}! 🎉")
                st.rerun()


def render_settings():
    render_header()
    render_section_header("⚙️", "Settings", "Configure your compliance platform")
    
    st.markdown("#### 🔑 API Configuration")
    c1, c2 = st.columns(2)
    with c1:
        groq_key = st.text_input("Groq API Key", value=st.session_state.get('groq_api_key', ''),
                                  type="password", help="Get free key at console.groq.com")
        if groq_key:
            st.session_state['groq_api_key'] = groq_key
            render_alert("API key saved!", "success")
    with c2:
        st.markdown("""
        <div class="premium-card">
            <div class="card-title" style="color: var(--text-primary);">🔗 Supported Providers</div>
            <div style="margin-top: 1rem; color: var(--text-secondary); font-size: 0.9rem;">
                <strong style="color: var(--accent-gold);">Groq (Recommended)</strong><br>
                Free: 30 req/min • Llama 3, Mixtral<br>
                <a href="https://console.groq.com" target="_blank" style="color: var(--accent-primary);">Get API Key →</a>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("#### 🏢 Company Settings")
    company = st.text_input("Company Name", value=st.session_state['company_name'])
    st.session_state['company_name'] = company
    
    st.markdown("---")
    st.markdown("#### 🗑️ Data Management")
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("Clear Documents", use_container_width=True):
            st.session_state['documents'] = []
            render_alert("Documents cleared!", "success")
    with c2:
        if st.button("Clear History", use_container_width=True):
            st.session_state['analysis_history'] = []
            render_alert("History cleared!", "success")
    with c3:
        if st.button("Reset All", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            init_session_state()
            render_alert("All data reset!", "success")


def main():
    render_sidebar()
    page = st.session_state.get('current_page', 'dashboard')
    {'dashboard': render_dashboard, 'analysis': render_analysis, 'reports': render_reports,
     'pricing': render_pricing, 'settings': render_settings}.get(page, render_dashboard)()
    
    st.markdown("""
    <div class="app-footer">
        <div style="margin-bottom: 0.5rem;">⚔️ AUDIT-READY SENTINEL v3.0 — Crimson Edition</div>
        <div>Built for compliance teams worldwide</div>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
