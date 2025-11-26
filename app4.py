import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Sheets Tools Hub",
    page_icon="📊",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        font-family: 'Poppins', sans-serif;
    }
    
    .main-title {
        text-align: center;
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00d4ff, #7b2cbf, #e94560);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from { filter: drop-shadow(0 0 5px rgba(0, 212, 255, 0.3)); }
        to { filter: drop-shadow(0 0 20px rgba(0, 212, 255, 0.6)); }
    }
    
    .subtitle {
        text-align: center;
        color: #a0a0a0;
        font-size: 1.1rem;
        margin-bottom: 3rem;
    }
    
    .card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .card:hover {
        transform: translateY(-5px);
        border-color: rgba(0, 212, 255, 0.5);
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
    }
    
    .card-title {
        color: #ffffff;
        font-size: 1.4rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .card-desc {
        color: #b0b0b0;
        font-size: 0.95rem;
        margin-bottom: 1rem;
    }
    
    .stLinkButton > a {
        background: linear-gradient(135deg, #00d4ff 0%, #7b2cbf 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 2rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
    }
    
    .stLinkButton > a:hover {
        transform: scale(1.02) !important;
        box-shadow: 0 10px 30px rgba(0, 212, 255, 0.4) !important;
    }
    
    .icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }
    
    .footer {
        text-align: center;
        color: #606060;
        margin-top: 3rem;
        padding: 1rem;
        font-size: 0.85rem;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Main title
st.markdown('<h1 class="main-title">📊 Sheets Tools Hub</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Your one-stop destination for Google Sheets utilities</p>', unsafe_allow_html=True)

# Create columns for the cards
col1, col2, col3 = st.columns(3)

# Tool 1 - Sheets Checking
with col1:
    st.markdown("""
    <div class="card">
        <div class="icon">✅</div>
        <div class="card-title">Sheets Checking</div>
        <div class="card-desc">Verify and check your Google Sheets data for accuracy and completeness.</div>
    </div>
    """, unsafe_allow_html=True)
    st.link_button("Open Tool →", "https://sheets-checking.streamlit.app/", use_container_width=True)

# Tool 2 - Sheets Duplicate
with col2:
    st.markdown("""
    <div class="card">
        <div class="icon">🔄</div>
        <div class="card-title">Sheets Duplicate</div>
        <div class="card-desc">Find and manage duplicate entries in your spreadsheets efficiently.</div>
    </div>
    """, unsafe_allow_html=True)
    st.link_button("Open Tool →", "https://sheets-duplicate.streamlit.app/", use_container_width=True)

# Tool 3 - Sheets Validation
with col3:
    st.markdown("""
    <div class="card">
        <div class="icon">🛡️</div>
        <div class="card-title">Sheets Validation</div>
        <div class="card-desc">Validate your spreadsheet data against custom rules and formats.</div>
    </div>
    """, unsafe_allow_html=True)
    st.link_button("Open Tool →", "https://sheets-validation.streamlit.app/", use_container_width=True)

# Spacer
st.markdown("<br><br>", unsafe_allow_html=True)

# Inspirational Quote for Data Team
st.markdown("""
<div style="
    text-align: center;
    padding: 2rem;
    margin: 2rem auto;
    max-width: 700px;
    background: rgba(255, 255, 255, 0.03);
    border-left: 4px solid #00d4ff;
    border-radius: 0 15px 15px 0;
">
    <p style="
        font-size: 1.3rem;
        font-style: italic;
        color: #e0e0e0;
        margin-bottom: 1rem;
        line-height: 1.6;
    ">"Data is the new oil. It's valuable, but if unrefined, it cannot really be used."</p>
    <p style="
        color: #00d4ff;
        font-weight: 600;
        font-size: 1rem;
    ">— Clive Humby</p>
    <p style="
        color: #888;
        font-size: 0.9rem;
        margin-top: 1.5rem;
    ">🚀 Keep refining, keep transforming, keep excelling — Data Team!</p>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown('<div class="footer">Made with ❤️ by the Data Team</div>', unsafe_allow_html=True)

