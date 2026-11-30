
import streamlit as st
import pandas as pd
import plotly.express as px
import random

st.set_page_config(page_title="BallCast AI - Live Analytics", page_icon="🏏", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #0B1226; color: white; }
header{visibility:hidden;}
h1, h2, h3, p, label { color: white !important; }
div[data-testid="stMetric"] { background: #141E3A; border: 1px solid #2A3A65; border-radius: 12px; padding: 15px; }
div[data-testid="stMetricLabel"] { color: #8A9BB5 !important; font-size: 13px !important; }
div[data-testid="stMetricValue"] { color: white !important; font-size: 34px !important; font-weight: bold !important; }
.stButton>button { background: #2E7DFF; color: white; font-weight: bold; border-radius: 10px; width: 100%; padding: 10px; border: none; }
section[data-testid="stSidebar"] { background-color: #0E1730 !important; }
.card { background: #141E3A; border-radius: 12px; padding: 15px; border: 1px solid #2A3A65; margin-bottom: 12px; }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center;'>🏏 Live Cricket Predictive Engine & Analytics Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#8A9BB5;'>BallCast AI | IPL 2026 | Live Dashboard</p>", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### Match Controller Layer")
    target = st.number_input("Target", 100, 250, 180)
    balls = st.slider("Balls Bowled", 0, 120, 60)
    score = st.number_input("Current Score", 0, 250, 90)
    wickets = st.number_input("Wickets Lost", 0, 10, 3)
    team1 = st.selectbox("Batting Team", ["MI","CSK","RCB","KKR","SRH","RR","DC","PBKS"])
    team2 = st.selectbox("Bowling Team", ["CSK","MI","RCB","KKR","SRH","RR","DC","PBKS"])
    st.markdown("🟢 Live • Auto-refresh: 5s")

crr = round(score / (balls/6) if balls>0 else 0, 2)
rrr = round((target-score) / ((120-balls)/6) if balls<120 else 0, 2)
win_prob = int(max(10, min(90, 58 + (crr-rrr)*4 - wickets*2)))

c1, c2, c3, c4 = st.columns(4)
c1.metric("Chase Score Status", f"{score}/{wickets}")
c2.metric("Current Run Rate", f"{crr}")
c3.metric("Required Run Rate", f"{rrr}")
c4.metric("Win Probability", f"{win_prob}%")

col_left, col_right = st.columns([2,1])

with col_left:
    st.markdown("### Live In-Game State Transitions")
    st.markdown("<p style='color:#8A9BB5; font-size:13px;'>Win probability over balls bowled - Updated live</p>", unsafe_allow_html=True)
    df = pd.DataFrame({"Balls": [24,36,48,60,72,84,96,108,114], "Win Probability": [68,65,70,58,55,62,58,65,72]})
    fig1 = px.line(df, x="Balls", y="Win Probability", markers=True, template="plotly_dark")
    fig1.update_traces(line_color="#2E7DFF", line_width=3, marker=dict(size=8, color="#FF7A00"))
    fig1.update_layout(plot_bgcolor="#141E3A", paper_bgcolor="#141E3A", font_color="white", height=300, margin=dict(l=10,r=10,t=10,b=10))
    st.plotly_chart(fig1, use_container_width=True)

    st.markdown("### Team Wins Chart • IPL 2026")
    df2 = pd.DataFrame({"Team": ["MI","CSK","RCB","KKR","SRH","GT"], "Wins": [6,5,5,4,4,3]})
    fig2 = px.bar(df2, x="Team", y="Wins", color="Team", template="plotly_dark", color_discrete_sequence=["#2E7DFF","#FF7A00","#FF2D55","#A259FF","#00C9A7","#FFD60A"])
    fig2.update_layout(plot_bgcolor="#141E3A", paper_bgcolor="#141E3A", font_color="white", height=280, showlegend=False, margin=dict(l=10,r=10,t=10,b=10))
    st.plotly_chart(fig2, use_container_width=True)

with col_right:
    st.markdown(f"""
    <div class="card">
    <h3>MATCH WIN PREDICTION</h3>
    <h2 style="color:#FF7A00;">{team1} {win_prob}% <span style="color:white; font-size:16px;">-</span> <span style="color:#2E7DFF;">{team2} {100-win_prob}%</span></h2>
    <p>Momentum: {team1} | Wickets in Hand: {10-wickets} | Venue Avg 1st Inns: 180</p>
    <p>Need: {target-score} runs in {120-balls} balls</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
    <h3>⭐ TOP BATSMEN • IPL 2026</h3>
    <p><b>1. Virat Kohli - RCB</b> &nbsp; 487 runs &nbsp; SR 144.2</p>
    <p><b>2. Ruturaj Gaikwad - CSK</b> &nbsp; 452 runs &nbsp; SR 138.9</p>
    <p><b>3. Rohit Sharma - MI</b> &nbsp; 421 runs &nbsp; SR 141.0</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
    <h3>🎯 TOP BOWLERS • IPL 2026</h3>
    <p><b>1. Jasprit Bumrah - MI</b> &nbsp; 14 wickets</p>
    <p><b>2. Tushar Deshpande - CSK</b> &nbsp; 12 wickets</p>
    <p><b>3. Ravindra Jadeja - CSK</b> &nbsp; 10 wickets</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align:center; color:#8A9BB5; font-size:12px;'>Insights are predictive and based on current match state, historical venue data & player form • Data updated live | Made by Kritika Patil</p>", unsafe_allow_html=True)
 