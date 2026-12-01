import streamlit as st
import pandas as pd
import time
import random

st.set_page_config(page_title="IPL - Live Predictive Engine", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #0E1628; }
h1,h2,h3,h4,p,span,label { color: white !important; }
section[data-testid="stSidebar"] { background: linear-gradient(180deg, #1E1B4B 0%, #0E1628 100%) !important; border-right: 3px solid #FF6B35 !important; }
section[data-testid="stSidebar"] h3 { color: #FF6B35 !important; }
div[data-testid="stSelectbox"] > div > div { background-color: #1A243A !important; color: white !important; border: 1px solid #FF6B35 !important; }
div[data-testid="stSelectbox"] span, div[data-testid="stSelectbox"] div { color: white !important; }
div[data-baseweb="popover"] div, div[data-baseweb="menu"] div, ul[data-baseweb="menu"] li { background-color: #1A243A !important; color: white !important; }
div[data-testid="stNumberInput"] > div > div > input { background-color: #1A243A !important; color: white !important; border: 1px solid #FF6B35 !important; }
div[data-testid="stNumberInput"] button { background-color: #FF6B35 !important; color: white !important; }
</style>
""", unsafe_allow_html=True)

# --- LIVE STATE - HA LAKSHAT THEV ---
if "score" not in st.session_state:
    st.session_state.score = 142
    st.session_state.wickets = 4
    st.session_state.balls = 92  # 15.2 overs = 92 balls
    st.session_state.history = [72, 65, 68, 60, 62]
    st.session_state.overs_list = [5, 8, 10, 12, 15]

st.markdown("### 🏏 IPL • Live Predictive Engine")
st.caption("🟢 LIVE • Ball-by-ball update hotay")

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("### 🎛️ Match Controller Layer")
    live_mode = st.toggle("🔴 LIVE MODE ON / OFF", value=True)
    st.caption("ON asel tar dar 3 sec la score badlel")
    team1 = st.selectbox("Batting Team", ["MI","CSK","RCB","KKR","SRH"])
    team2 = st.selectbox("Bowling Team", ["CSK","MI","RCB","KKR","SRH"])
    target = st.number_input("Target", value=191)
    venue = st.selectbox("Venue", ["Wankhede Stadium","Chepauk","Eden Gardens"])
    if st.button("🔄 Reset Match"):
        st.session_state.score = 142
        st.session_state.wickets = 4
        st.session_state.balls = 92
        st.session_state.history = [72, 65, 68, 60, 62]
        st.rerun()

# --- LIVE LOGIC: DAR 3 SEC LA BALL ---
if live_mode and st.session_state.balls < 120 and st.session_state.score < target:
    time.sleep(3)
    run = random.choice([0, 0, 1, 1, 2, 4, 6, 1])  # Ball var kiti run
    out = random.random() < 0.08  # 8% chance out
    st.session_state.score += run
    st.session_state.balls += 1
    if out and st.session_state.wickets < 10:
        st.session_state.wickets += 1
    # History madhe add kar - graph sathi
    st.session_state.history.append(st.session_state.history[-1] + random.randint(-4, 4))
    st.session_state.overs_list.append(round(st.session_state.balls/6, 1))
    st.rerun()

# --- CALCULATION - LIVE ---
score = st.session_state.score
wickets = st.session_state.wickets
balls = st.session_state.balls
overs = round(balls/6, 1)
balls_left = 120 - balls
crr = round(score/(balls/6), 2) if balls>0 else 0
rrr = round((target-score)/(balls_left/6), 2) if balls_left>0 else 0
win_prob = int(max(10, min(95, 58 + (crr-rrr)*4 - wickets*2)))
prob2 = 100 - win_prob

# --- TOP CARDS - LIVE NUMBER ---
k1, k2, k3, k4 = st.columns(4)
with k1: st.metric("Chase Score Status", f"{score}/{wickets}")
with k2: st.metric("Current Run Rate", f"{crr}")
with k3: st.metric("Required Run Rate", f"{rrr}")
with k4: st.metric("Win Probability", f"{win_prob}%")

# --- LIVE SCORE CARD ---
c1, c2 = st.columns([1.5, 1])
with c1:
    st.markdown(f"""
    <div style="background:#1A243A; padding:20px; border-radius:15px; border:1px solid #2A3A5A;">
    <span style="color:#FF6B35; font-weight:bold;">🔴 LIVE • {team1} {score}/{wickets} ({overs} Overs)</span><br>
    <span style="color:#9AA8C7;">{team1} vs {team2} • {venue} • Need {target-score} runs in {balls_left} balls</span>
    <p style="color:white;">Last Ball: <b style="color:#FBBF24;">Live update hotay...</b></p>
    <p style="color:white;">🏏 Rohit Sharma 58* • 🎯 Jadeja bowling</p>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #FF6B35 0%, #FF3D00 100%); padding:20px; border-radius:15px; text-align:center;">
    <b style="color:white;">MATCH WIN PREDICTION</b><br>
    <h2 style="color:white;">{team1} {win_prob}% — {team2} {prob2}%</h2>
    </div>
    """, unsafe_allow_html=True)

# --- GRAPH - LIVE HALNARA ---
st.markdown("#### 📈 Live Win Probability - Ball by Ball")
df = pd.DataFrame({"Overs": st.session_state.overs_list, "Win Prob": st.session_state.history})
st.line_chart(df.set_index("Overs"), height=250)

st.caption("Live Mode ON asel tar page swatah refresh hoil aani score vadhat rahil. OFF kela tar thambel.")
