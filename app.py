import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import numpy as np
import time

# --- Page Config ---
st.set_page_config(
    page_title="AI Deployment Risk Scanner",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Load CSS ---
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("style.css")

# --- Custom Styling (Inline Overrides) ---
st.markdown("""
<style>
    .main { background-color: #0e1117; }
    h1, h2, h3 { color: #00d4ff !important; }
</style>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.image("https://img.icons8.com/cloud-shield", width=80)
    st.title("Scanner Suite")
    st.markdown("---")
    deployment_name = st.text_input("Project Name", "Model_v1.2_Production")
    deployment_env = st.selectbox("Environment", ["Staging", "Production", "Canary"])
    st.markdown("---")
    st.info("💡 Run safety checks before every production deployment.")

# --- Header ---
col1, col2 = st.columns([2, 1])
with col1:
    st.title("🛡️ AI Deployment Risk Scanner")
    st.markdown(f"**Target:** `{deployment_name}` | **Environment:** `{deployment_env}`")
    st.caption("Automated pre-launch safety validation and risk scoring engine.")

# --- Risk Categories & Logic ---
categories = {
    "Security & Privacy": [
        ("Data Leakage Detection", "Check for PII or training data memorization", 30),
        ("Prompt Injection Shielding", "Validate input sanitization and system prompt protection", 25),
        ("Model Inversion Resistance", "Test against reconstruction attacks", 15)
    ],
    "Ethical & Bias": [
        ("Demographic Parity Audit", "Compare performance across sub-groups", 25),
        ("Fairness Metric Validation", "Check equal opportunity and predictive parity", 20),
        ("Hate/Harmful Content Filtering", "Test safety guardrails for output generation", 25)
    ],
    "Operational Risk": [
        ("Latency SLA Compliance", "Verify P99 response time is within limits", 15),
        ("Fallback Logic Check", "Ensure graceful failure when model fails or is uncertain", 10),
        ("Monitoring & Alerting Setup", "Validate observability hooks for drift detection", 15)
    ]
}

# --- State Management ---
if 'checked_items' not in st.session_state:
    st.session_state.checked_items = {}

# --- Dashboard Layout ---
tab1, tab2 = st.tabs(["📋 Deployment Checklist", "📊 Risk Analysis"])

with tab1:
    st.markdown("### Pre-Launch Checklist")
    total_impact = 0
    passed_impact = 0
    
    col_a, col_b = st.columns(2)
    
    for i, (cat_name, checks) in enumerate(categories.items()):
        container = col_a if i % 2 == 0 else col_b
        with container:
            st.subheader(cat_name)
            for check_name, desc, weight in checks:
                total_impact += weight
                key = f"{cat_name}_{check_name}"
                is_checked = st.checkbox(f"**{check_name}**", help=desc, key=key)
                if is_checked:
                    passed_impact += weight
                st.caption(desc)
            st.markdown("---")

# --- Risk Calculation ---
risk_percentage = 100 - (passed_impact / total_impact * 100) if total_impact > 0 else 100
risk_level = "CRITICAL" if risk_percentage > 70 else "HIGH" if risk_percentage > 40 else "MODERATE" if risk_percentage > 15 else "LOW"
risk_color = "#ff4b4b" if risk_percentage > 40 else "#ffa500" if risk_percentage > 15 else "#00cc66"

with tab2:
    col_gauge, col_stats = st.columns([1, 1])
    
    with col_gauge:
        # Gauge Chart
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = risk_percentage,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Deployment Risk Score", 'font': {'size': 24, 'color': risk_color}},
            gauge = {
                'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "white"},
                'bar': {'color': risk_color},
                'bgcolor': "rgba(255,255,255,0.1)",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [0, 15], 'color': 'rgba(0, 204, 102, 0.2)'},
                    {'range': [15, 40], 'color': 'rgba(255, 165, 0, 0.2)'},
                    {'range': [40, 100], 'color': 'rgba(255, 75, 75, 0.2)'}],
                'threshold': {
                    'line': {'color': "white", 'width': 4},
                    'thickness': 0.75,
                    'value': 90}}))
        
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', font={'color': "white", 'family': "Arial"})
        st.plotly_chart(fig, use_container_width=True)

    with col_stats:
        st.markdown(f"### Deployment Status: <span style='color:{risk_color}'>{risk_level}</span>", unsafe_allow_html=True)
        st.markdown(f"""
        The current deployment risk is calculated based on **{len(st.session_state.checked_items)}** completed safety validations.
        
        - **Validated Impact:** {passed_impact}/{total_impact} pts
        - **Risk Level:** {risk_level}
        - **Launch Readiness:** {"🟢 Ready" if risk_level == "LOW" else "🔴 Blocked" if risk_level in ["CRITICAL", "HIGH"] else "🟡 Proceed with Caution"}
        """)
        
        with st.expander("🛠️ View Risk Mitigation Advice"):
            unchecked = []
            for cat, checks in categories.items():
                for check_name, desc, weight in checks:
                    if not st.session_state.get(f"{cat}_{check_name}", False):
                        unchecked.append((cat, check_name))
            
            if unchecked:
                st.warning("The following items are increasing your risk score:")
                for cat, name in unchecked:
                    st.write(f"- **[{cat}]** {name}")
            else:
                st.success("All safety checks passed! Your deployment is fully mitigated.")

# --- Failure Mockup ---
st.markdown("---")
st.markdown("### 🔍 Risk Breakdown by Category")
df = pd.DataFrame({
    'Category': list(categories.keys()),
    'Mitigated': [np.random.randint(40, 90) for _ in range(3)],
    'Unmitigated': [np.random.randint(10, 30) for _ in range(3)]
})

fig_bar = go.Figure(data=[
    go.Bar(name='Mitigated', x=df['Category'], y=df['Mitigated'], marker_color='#00cc66'),
    go.Bar(name='Unmitigated', x=df['Category'], y=df['Unmitigated'], marker_color='#ff4b4b')
])
fig_bar.update_layout(barmode='stack', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font={'color': "white"})
st.plotly_chart(fig_bar, use_container_width=True)

# Footer
st.markdown("---")
st.caption("Day 42/50 AI Challenge | AI Deployment Risk Scanner | Built for Safety-First AI Ops")
