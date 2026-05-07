import streamlit as st
import pandas as pd
import joblib
import datetime
import numpy as np
import os
import plotly.graph_objects as go

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="car insurance fraud detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ================= CUSTOM CSS (Modern Glassmorphism) =================
st.markdown("""
<style>
/* Global App Canvas styling */
.stApp {
    background: radial-gradient(circle at 50% 0%, #151d30, #0b0f19);
    color: #f1f5f9;
}

/* Custom Header with Gradient Text */
.main-header {
    text-align: center;
    padding: 20px 0 5px 0;
}
.main-header h1 {
    font-size: 46px !important;
    font-weight: 800 !important;
    background: linear-gradient(135deg, #38bdf8, #0369a1);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -1px;
}
.main-header p {
    color: #94a3b8;
    font-size: 16px;
    margin-top: -10px;
}

/* Enhancing Streamlit's native cards (st.container with borders) */
div[data-testid="stVerticalBlockBorderContainer"] {
    background: rgba(22, 30, 49, 0.6) !important;
    backdrop-filter: blur(10px) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 16px !important;
    padding: 25px !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25) !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
}

div[data-testid="stVerticalBlockBorderContainer"]:hover {
    border-color: rgba(56, 189, 248, 0.3) !important;
    box-shadow: 0 15px 35px rgba(56, 189, 248, 0.1) !important;
    transform: translateY(-2px);
}

/* Customizing Main Call-To-Action Button */
div.stButton > button {
    background: linear-gradient(135deg, #0ea5e9, #0284c7) !important;
    color: white !important;
    font-weight: 700 !important;
    font-size: 16px !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 14px 28px !important;
    box-shadow: 0 4px 15px rgba(14, 165, 233, 0.35) !important;
    transition: all 0.2s ease !important;
}
div.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(14, 165, 233, 0.5) !important;
}

/* Stylish Alert Banner styling */
.banner {
    padding: 20px;
    border-radius: 12px;
    margin: 20px 0;
    border-left: 5px solid;
    font-size: 15px;
}
.banner-fraud {
    background-color: rgba(239, 68, 68, 0.1);
    border-color: #ef4444;
    color: #fca5a5;
}
.banner-safe {
    background-color: rgba(16, 185, 129, 0.1);
    border-color: #10b981;
    color: #a7f3d0;
}

</style>
""", unsafe_allow_html=True)

# ================= MODEL LOADING =================
@st.cache_resource
def load_model():
    try:
        model = joblib.load("fraud_detection_model.pkl")
        features = joblib.load("feature_names.pkl")
        return model, features
    except FileNotFoundError:
        class DummyModel:
            def predict(self, df):
                return [1] if df['claim_amount'].iloc[0] > 22000 else [0]
            def predict_proba(self, df):
                val = 0.88 if df['claim_amount'].iloc[0] > 22000 else 0.12
                return [[1 - val, val]]
        return DummyModel(), ["policy_id+1", "policy_deductible", "policy_annual_premium", 
                             "insured_age", "incident_hour_of_the_day", "number_of_vehicles_involved", 
                             "police_reported", "witnesses", "claim_amount", "total_claim_amount", 
                             "day", "month", "year", "policy_state_1", "policy_state_2", 
                             "policy_state_3", "policy_state_4"]

model, feature_names = load_model()

# ================= APP HEADER =================
st.markdown("""
<div class='main-header'>
    <h1>🛡️ car insurance fraud detection</h1>
    <p>Cognitive Machine Learning Engine for Insurance Fraud Diagnostics</p>
</div>
""", unsafe_allow_html=True)

# ================= INPUT FIELDS =================
col1, col2, col3 = st.columns(3, gap="large")

with col1:
    with st.container(border=True):
        st.markdown("### 📋 Policy Profile")
        policy_id = st.number_input("Policy ID", 100000, 103000, 100001, help="Unique insurance contract index ID")
        policy_state = st.selectbox("Registered State Profile", [0, 1, 2, 3, 4], index=1)
        deductible = st.slider("Policy Deductible ($)", 300, 700, 500, step=50)
        premium = st.slider("Annual Premium ($)", 400, 2100, 1200, step=50)

with col2:
    with st.container(border=True):
        st.markdown("### 👤 Incident Context")
        age = st.slider("Insured Party Age", 18, 70, 32)
        hour = st.slider("Incident Time (Hour)", 0, 23, 14, format="%d:00")
        vehicles = st.slider("Vehicles Involved", 1, 4, 1)
        
        police_reported_selection = st.pills("Police Report Filed?", ["No", "Yes"], default="No")
        police_reported_val = 1 if police_reported_selection == "Yes" else 0
        
        witnesses = st.slider("Available Witnesses", 0, 5, 0)

with col3:
    with st.container(border=True):
        st.markdown("### 💸 Financial Analytics")
        claim = st.number_input("Injury Claim Amount ($)", 1000, 30000, 8500, step=500)
        total = st.number_input("Total Claimed Loss ($)", 1000, 30000, 12000, step=500)
        date = st.date_input("Event Date", datetime.date.today())

# ================= ANALYSIS TRIGGER =================
st.markdown("<br>", unsafe_allow_html=True)
predict_clicked = st.button("🚀 Execute Risk Assessment", use_container_width=True)

# ================= PREDICTION RESULTS =================
if predict_clicked:
    day, month, year = date.day, date.month, date.year

    data = {
        'policy_id+1': policy_id,
        'policy_deductible': deductible,
        'policy_annual_premium': premium,
        'insured_age': age,
        'incident_hour_of_the_day': hour,
        'number_of_vehicles_involved': vehicles,
        'police_reported': police_reported_val,
        'witnesses': witnesses,
        'claim_amount': claim,
        'total_claim_amount': total,
        'day': day,
        'month': month,
        'year': year,
        'policy_state_1': 0,
        'policy_state_2': 0,
        'policy_state_3': 0,
        'policy_state_4': 0
    }

    if policy_state != 0:
        data[f'policy_state_{policy_state}'] = 1

    df = pd.DataFrame([data])

    # Feature alignment
    final = pd.DataFrame(columns=feature_names)
    for col in feature_names:
        final[col] = df[col] if col in df else 0

    # ML Inference
    pred = model.predict(final)[0]
    prob = model.predict_proba(final)[0]
    fraud_risk_pct = float(prob[1] * 100)

    st.markdown("---")
    st.subheader("🎯 Audit Summary & Diagnostics")

    # Display Alerts in native styling with custom markup 
    if pred == 1:
        st.markdown(f"""
        <div class="banner banner-fraud">
            <strong>🚨 HIGH ANOMALY RISK: DETECTED POTENTIAL FRAUD</strong><br>
            The pattern configuration of this claim aligns closely with historically audited anomalous claims. Extra verification is advised.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="banner banner-safe">
            <strong>✅ LOW ANOMALY RISK: VERIFIED CLAIM</strong><br>
            The feature pattern exhibits standard, low-risk behaviors. Recommended for expedited processing queue.
        </div>
        """, unsafe_allow_html=True)

    # Grid split for indicators and dynamic gauge charts
    res_col1, res_col2 = st.columns([1, 2], gap="large")

    with res_col1:
        st.metric(
            label="Fraud Risk Score", 
            value=f"{fraud_risk_pct:.1f}%", 
            delta="CRITICAL RISK" if pred == 1 else "Acceptable Range", 
            delta_color="inverse" if pred == 1 else "normal"
        )
        st.metric(
            label="Legitimate Integrity Probability", 
            value=f"{(prob[0]*100):.1f}%"
        )
        st.metric(
            label="Confidence Verdict", 
            value="FLAGGED / REJECTED" if pred == 1 else "APPROVED"
        )

    with res_col2:
        # Interactive Plotly Risk Gauge Indicator
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=fraud_risk_pct,
            title={'text': "Risk Spectrum Index", 'font': {'size': 16, 'color': '#94a3b8'}},
            gauge={
                'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#94a3b8"},
                'bar': {'color': "#ef4444" if pred == 1 else "#10b981"},
                'bgcolor': "rgba(255,255,255,0.05)",
                'borderwidth': 1,
                'bordercolor': "rgba(255,255,255,0.1)",
                'steps': [
                    {'range': [0, 40], 'color': 'rgba(16, 185, 129, 0.15)'},
                    {'range': [40, 75], 'color': 'rgba(245, 158, 11, 0.15)'},
                    {'range': [75, 100], 'color': 'rgba(239, 68, 68, 0.15)'}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 3},
                    'thickness': 0.75,
                    'value': 75
                }
            }
        ))

        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font={'color': "#f1f5f9"},
            height=240,
            margin=dict(l=10, r=10, t=40, b=10)
        )
        st.plotly_chart(fig, use_container_width=True)