import streamlit as st

st.set_page_config(
    page_title="AI Business Intelligence Suite",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
* { font-family: 'Inter', sans-serif; }

p, h1, h2, h3, h4, h5, label, .stMarkdown { color: #ffffff !important; }

.stApp { background: radial-gradient(ellipse at top, #0a0a1a 0%, #0d0d2e 50%, #050510 100%); }

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d0d2e 0%, #0a0a1a 100%);
    border-right: 1px solid rgba(255,255,255,0.08);
}

.hero-section {
    text-align: center;
    padding: 3rem 0;
}

.hero-title {
    font-size: 4rem;
    font-weight: 900;
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399, #60a5fa, #a78bfa);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 1rem;
}

.hero-subtitle {
    color: rgba(255,255,255,0.5) !important;
    font-size: 1.2rem;
    margin-bottom: 2rem;
}

.module-card {
    background: linear-gradient(135deg, rgba(255,255,255,0.05), rgba(255,255,255,0.02));
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 24px;
    text-align: center;
    margin: 8px 0;
    transition: all 0.3s ease;
    cursor: pointer;
}

.module-card:hover {
    border-color: rgba(167,139,250,0.4);
    background: linear-gradient(135deg, rgba(167,139,250,0.1), rgba(96,165,250,0.05));
}

.stats-bar {
    background: linear-gradient(90deg, rgba(167,139,250,0.1), rgba(96,165,250,0.1), rgba(52,211,153,0.1));
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 20px 30px;
    display: flex;
    justify-content: space-around;
    margin: 2rem 0;
}

.divider {
    border: none;
    border-top: 1px solid rgba(255,255,255,0.06);
    margin: 2rem 0;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-section">
    <p class="hero-title">🚀 AI Business Intelligence Suite</p>
    <p class="hero-subtitle">Your complete AI-powered platform for business analytics, finance, and intelligence</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="stats-bar">
    <div style="text-align:center;">
        <p style="font-size:2rem; font-weight:800; color:#a78bfa; margin:0;">8</p>
        <p style="color:rgba(255,255,255,0.5); margin:0; font-size:0.9rem;">AI Modules</p>
    </div>
    <div style="text-align:center;">
        <p style="font-size:2rem; font-weight:800; color:#60a5fa; margin:0;">∞</p>
        <p style="color:rgba(255,255,255,0.5); margin:0; font-size:0.9rem;">Data Sources</p>
    </div>
    <div style="text-align:center;">
        <p style="font-size:2rem; font-weight:800; color:#34d399; margin:0;">AI</p>
        <p style="color:rgba(255,255,255,0.5); margin:0; font-size:0.9rem;">Powered</p>
    </div>
    <div style="text-align:center;">
        <p style="font-size:2rem; font-weight:800; color:#fbbf24; margin:0;">Live</p>
        <p style="color:rgba(255,255,255,0.5); margin:0; font-size:0.9rem;">Real-time Data</p>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown("## 🎯 Select a Module to Get Started")
st.markdown("##### Use the sidebar to navigate between modules or click below!")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="module-card">
        <p style="font-size:3rem; margin-bottom:12px;">📊</p>
        <p style="font-weight:700; font-size:1.1rem; margin-bottom:8px;">BI Dashboard</p>
        <p style="color:rgba(255,255,255,0.5); font-size:0.9rem;">Upload data and get instant AI insights</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="module-card">
        <p style="font-size:3rem; margin-bottom:12px;">📈</p>
        <p style="font-weight:700; font-size:1.1rem; margin-bottom:8px;">Stock Analyzer</p>
        <p style="color:rgba(255,255,255,0.5); font-size:0.9rem;">Live prices with AI buy/sell signals</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="module-card">
        <p style="font-size:3rem; margin-bottom:12px;">🔍</p>
        <p style="font-weight:700; font-size:1.1rem; margin-bottom:8px;">Fraud Detection</p>
        <p style="color:rgba(255,255,255,0.5); font-size:0.9rem;">AI-powered transaction risk analysis</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="module-card">
        <p style="font-size:3rem; margin-bottom:12px;">👥</p>
        <p style="font-weight:700; font-size:1.1rem; margin-bottom:8px;">HR System</p>
        <p style="color:rgba(255,255,255,0.5); font-size:0.9rem;">AI resume ranking and candidate scoring</p>
    </div>
    """, unsafe_allow_html=True)

col5, col6, col7, col8 = st.columns(4)

with col5:
    st.markdown("""
    <div class="module-card">
        <p style="font-size:3rem; margin-bottom:12px;">📄</p>
        <p style="font-weight:700; font-size:1.1rem; margin-bottom:8px;">Document Analyzer</p>
        <p style="color:rgba(255,255,255,0.5); font-size:0.9rem;">Upload PDFs and get AI summaries</p>
    </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown("""
    <div class="module-card">
        <p style="font-size:3rem; margin-bottom:12px;">⚙️</p>
        <p style="font-weight:700; font-size:1.1rem; margin-bottom:8px;">Process Analyzer</p>
        <p style="color:rgba(255,255,255,0.5); font-size:0.9rem;">Optimize business processes with AI</p>
    </div>
    """, unsafe_allow_html=True)

with col7:
    st.markdown("""
    <div class="module-card">
        <p style="font-size:3rem; margin-bottom:12px;">💰</p>
        <p style="font-weight:700; font-size:1.1rem; margin-bottom:8px;">Mutual Fund Analyzer</p>
        <p style="color:rgba(255,255,255,0.5); font-size:0.9rem;">Compare and analyze mutual funds</p>
    </div>
    """, unsafe_allow_html=True)

with col8:
    st.markdown("""
    <div class="module-card">
        <p style="font-size:3rem; margin-bottom:12px;">💼</p>
        <p style="font-weight:700; font-size:1.1rem; margin-bottom:8px;">Portfolio Optimizer</p>
        <p style="color:rgba(255,255,255,0.5); font-size:0.9rem;">AI-powered investment portfolio analysis</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center; padding:20px;">
    <p style="color:rgba(255,255,255,0.3); font-size:0.9rem;">Built with Python, Streamlit, Groq AI, Plotly & yfinance</p>
    <p style="color:rgba(255,255,255,0.3); font-size:0.9rem;">by Jenish Soni | BTech AI & Data Science</p>
</div>
""", unsafe_allow_html=True)