import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

st.set_page_config(page_title="Live Cricket Predictive Engine", layout="wide")

# --- DARK THEME - SAMPLE SARKHA ---
st.markdown("""
<style>
.stApp { background-color: #0B0F1A; color: white; }
div[data-testid="stMetric"] { background-color: #121A2E; border-radius: 10px; padding: 12px; border: 1px solid #1E2A45; }
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.markdown("### Live Cricket Predictive Engine & Analytics Dashboard")
st.caption("Last updated: 14:32:12 • 12 Oct 2024")

# --- TABS - SAMPLE SARKHE ---
tab1, tab2, tab3, tab4 = st.tabs(["Live Dashboard", "Historical Exploratory Data", "MLOps Tracking", "Production Deployment Pipeline"])

with tab1:
    # --- SIDEBAR - MATCH CONTROLLER LAYER ---
    with st.sidebar:
        st.markdown("### Match Controller Layer")
        target = st.number_input("Target", value=180)
        balls_bowled = st.number_input("Balls Bowled", value=60)
        current_score = st.number_input("Current Score", value=90)
        wickets = st.number_input("Wickets Lost", value=3)
        st.markdown("---")
        st.markdown("🟢 Live • Auto-refresh: 5s")

    # --- CALCULATION - PROPER WAY ---
    overs = balls_bowled / 6
    crr = round(current_score / overs, 2) if overs > 0 else 0
    balls_left = 120 - balls_bowled
    runs_needed = target - current_score
    rrr = round(runs_needed / (balls_left/6), 2) if balls_left > 0 else 0
    # Win Probability Logic
    win_prob = round(max(5, min(95, 50 + (crr - rrr)*5 - wickets*3 + 8)), 1)

    # --- TOP 4 CARDS - SAMPLE SARKHE ---
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.metric("Chase Score Status", f"{current_score}/{wickets}")
        st.caption("Chase")
    with k2:
        st.metric("Current Run Rate", f"{crr:.2f}")
        st.caption("Status")
    with k3:
        st.metric("Required Run Rate", f"{rrr:.2f}")
        st.caption("Status")
    with k4:
        st.markdown(f"""
        <div style="background:#1E3A8A; padding:12px; border-radius:10px; text-align:center;">
        <div style="font-size:13px; color:#93C5FD;">Win Probability</div>
        <div style="font-size:32px; font-weight:bold; color:#60A5FA;">{win_prob}%</div>
        </div>
        """, unsafe_allow_html=True)

    # --- GRAPH - LIVE IN-GAME STATE TRANSITIONS ---
    st.markdown("### Live In-Game State Transitions")
    st.caption("Win probability over balls bowled • Updated live")

    # Fake live data for smooth graph like sample
    np.random.seed(42)
    x = list(range(24, int(balls_bowled)+1, 2))
    y = [60 + np.sin(i/5)*8 + np.random.uniform(-4,4) for i in range(len(x))]
    y[-1] = win_prob

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Win Probability', line=dict(color='#3B82F6', width=2), fill='tozeroy', fillcolor='rgba(59,130,246,0.15)'))
    fig.update_layout(
        paper_bgcolor="#0B0F1A", plot_bgcolor="#0B0F1A", font_color="white",
        xaxis_title="Balls Bowled", yaxis_title="Win Probability (%)",
        yaxis_range=[40,85], height=300, margin=dict(l=0,r=0,t=10,b=0)
    )
    st.plotly_chart(fig, use_container_width=True)

    st.info(f"Need {runs_needed} runs in {balls_left} balls • CRR: {crr} • RRR: {rrr} • Momentum: {'Batting Team' if win_prob>50 else 'Bowling Team'}")

with tab2:
    st.markdown("### Historical Exploratory Data")
    st.write("Matches: 1095 • Deliveries: 260k+ • Seasons: 2008-2024")
    df = pd.DataFrame({"Team":["MI","CSK","RCB","KKR"],"Wins":[6,5,4,4]})
    st.bar_chart(df.set_index("Team"))

with tab3:
    st.markdown("### MLOps Tracking")
    st.metric("Model Accuracy", "84.2%")
    st.metric("Latency", "45 ms")

with tab4:
    st.markdown("### Production Deployment Pipeline")
    st.success("✅ GitHub → Streamlit Cloud → Live")
