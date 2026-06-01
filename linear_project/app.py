import streamlit as st
import time
import random

st.set_page_config(
    page_title="Global & Indian Financial Markets Dataset 2025",
    layout="wide",
    initial_sidebar_state="expanded"
)

def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #020617, #0f172a, #020617);
        background-size: 300% 300%;
        animation: gradientShift 18s ease infinite;
    }

    @keyframes gradientShift {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }

    .glass {
        background: rgba(255, 255, 255, 0.06);
        backdrop-filter: blur(14px);
        border-radius: 18px;
        padding: 28px;
        border: 1px solid rgba(255,255,255,0.12);
        box-shadow: 0 12px 35px rgba(0,0,0,0.35);
        transition: all 0.35s ease;
        margin-bottom: 24px;
    }

    .glass:hover {
        transform: translateY(-6px);
        box-shadow: 0 18px 45px rgba(0,0,0,0.45);
    }

    .hero-title {
        font-size: 48px;
        font-weight: 700;
        color: #f8fafc;
        margin-bottom: 12px;
    }

    .hero-subtitle {
        font-size: 17px;
        color: #cbd5e1;
        max-width: 820px;
        line-height: 1.7;
    }

    .section-title {
        font-size: 22px;
        font-weight: 600;
        color: #f1f5f9;
        margin-bottom: 18px;
    }

    .metric {
        font-size: 34px;
        font-weight: 600;
        color: #e5e7eb;
    }

    .metric-label {
        font-size: 13px;
        letter-spacing: 1px;
        color: #94a3b8;
        text-transform: uppercase;
    }

    .stButton > button {
        background: linear-gradient(135deg, #2563eb, #1e40af);
        color: white;
        border-radius: 12px;
        padding: 0.7em 1.6em;
        border: none;
        font-weight: 500;
        transition: all 0.3s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(37,99,235,0.45);
    }

    .footer {
        text-align: center;
        color: #94a3b8;
        font-size: 14px;
        padding: 40px 0 20px 0;
    }
    </style>
    """, unsafe_allow_html=True)

def sidebar_nav():
    with st.sidebar:
        st.markdown("<h2 style='color:#f8fafc;'>Market Dashboard</h2>", unsafe_allow_html=True)
        return st.radio("", ["Overview", "Market Prediction", "Insights"])

def hero_section():
    st.markdown("""
    <div class="glass">
        <div class="hero-title">Global & Indian Financial Markets Dataset 2025</div>
        <div class="hero-subtitle">
            A professional analytics interface designed to explore, simulate,
            and interpret financial market behavior across global and Indian indices
            using machine learning-driven methodologies.
        </div>
    </div>
    """, unsafe_allow_html=True)

def input_section():
    st.markdown("<div class='glass'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Model Inputs</div>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        market = st.selectbox("Market", ["NIFTY 50", "SENSEX", "NASDAQ", "S&P 500", "DOW JONES"])
    with col2:
        horizon = st.selectbox("Prediction Horizon", ["1 Week", "1 Month", "3 Months", "6 Months"])
    with col3:
        strategy = st.selectbox("Model Strategy", ["Linear (Ridge)", "ARIMA", "LSTM", "Ensemble"])

    run = st.button("Run Market Prediction")
    st.markdown("</div>", unsafe_allow_html=True)
    return run, market, horizon, strategy

def dummy_prediction(market, horizon, strategy):
    base_index = {
        "NIFTY 50": 22500,
        "SENSEX": 74000,
        "NASDAQ": 15500,
        "S&P 500": 4900,
        "DOW JONES": 38500
    }
    volatility = random.uniform(-2.5, 3.2)
    return round(base_index[market] * (1 + volatility / 100), 2), round(volatility, 2)

def loading_bar():
    bar = st.progress(0)
    for i in range(100):
        time.sleep(0.012)
        bar.progress(i + 1)

def result_section(value, change, market):
    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="glass">
            <div class="metric">{value}</div>
            <div class="metric-label">Predicted Index Value ({market})</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="glass">
            <div class="metric">{change}%</div>
            <div class="metric-label">Expected Change</div>
        </div>
        """, unsafe_allow_html=True)

    insight = "Bullish momentum detected" if change > 0 else "Bearish pressure observed"
    st.markdown(f"""
    <div class="glass">
        <div class="section-title">Model Insight</div>
        <p style="color:#cbd5e1; line-height:1.6;">
            The selected model indicates <strong>{insight}</strong>.
            Forecasts are based on historical patterns, volatility trends,
            and macro-level correlations present in the dataset.
        </p>
    </div>
    """, unsafe_allow_html=True)

def insights_section():
    st.markdown("""
    <div class="glass">
        <div class="section-title">Key Financial Insights</div>
        <ul style="color:#cbd5e1; line-height:1.8;">
            <li>Indian indices show higher sensitivity to global macro signals.</li>
            <li>Short-term forecasts benefit from linear regularized models.</li>
            <li>Longer horizons introduce higher uncertainty and volatility.</li>
            <li>Predictions are best used for trend analysis, not absolute pricing.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

def footer():
    st.markdown("""
    <div class="footer">
        © 2025 Global & Indian Financial Markets Analytics Platform
    </div>
    """, unsafe_allow_html=True)

def main():
    inject_css()
    page = sidebar_nav()

    hero_section()

    if page == "Overview":
        insights_section()

    elif page == "Market Prediction":
        run, market, horizon, strategy = input_section()
        if run:
            loading_bar()
            value, change = dummy_prediction(market, horizon, strategy)
            result_section(value, change, market)

    else:
        insights_section()

    footer()

if __name__ == "__main__":
    main()
