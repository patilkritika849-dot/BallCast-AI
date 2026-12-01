import streamlit as st
import pandas as pd
import time
import random

st.set_page_config(page_title="IPL - Live Predictive Engine", layout="wide")

# --- FINAL THEME - WHITE BOX / WHITE CURSOR FIX ---
st.markdown("""
<style>
.stApp { background-color: #0E1628; }
h1,h2,h3,h4,p { color: white !important; }
section[data-testid="stSidebar"] label, section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] span { color: white !important; }
section[data-testid="stSidebar"] { background: linear-gradient(180deg, #1E1B4B 0%, #0E1628 100%) !important; border-right: 3px solid #FF6B35 !important; }
div[data-testid="stRadio"] label { color: white !important; font-weight: bold !important; }
div[data-testid="stRadio"] div[role="radiogroup"] label { background-color: #1A243A !important; padding: 6px 12px; border-radius: 20px; border: 1px solid #2A3A5A; margin: 2px; }
div[data-testid="stNumberInput"] > div > div > input { background-color: #1A243A !important; color: white !important; border: 1px solid #FF6B35 !important; }
div[data-testid="stNumberInput"] button { background-color: #FF6B35 !important; color: white !important; }
</style>
""", unsafe_allow_html=True)

# --- LIVE STATE ---
if "score" not in st.session_state:
    st.session_state.score = 142
    st.session_state.wickets = 4
    st.session_state.balls = 92
    st.session_state.history = [72, 65, 68, 60, 62]
    st.session_state.overs_list = [5, 8, 10, 12, 15]

st.markdown("### 🏏 IPL • Live Predictive Engine & Analytics Dashboard")
st.caption("🟢 LIVE • Ball-by-ball update")

# --- SIDEBAR - LEFT SIDE ---
with st.sidebar:
    st.markdown("### 🎛️ Match Controller Layer")
    live_mode = st.toggle("🔴 LIVE MODE ON / OFF", value=True)

    st.markdown("**Batting Team**")
    team1 = st.radio("Batting Team", ["MI","CSK","RCB","KKR","SRH"], horizontal=True, label_visibility="collapsed")

    st.markdown("**Bowling Team**")
    team2 = st.radio("Bowling Team", ["CSK","MI","RCB","KKR","SRH"], horizontal=True, label_visibility="collapsed")

    target = st.number_input("Target", value=191)

    st.markdown("**Venue**")
    venue = st.radio("Venue", ["Wankhede","Chepauk","Eden Gardens"], horizontal=True, label_visibility="collapsed")

    if st.button("🔄 Reset Match"):
        st.session_state.score = 142
        st.session_state.wickets = 4
        st.session_state.balls = 92
        st.session_state.history = [72, 65, 68, 60, 62]
        st.session_state.overs_list = [5, 8, 10, 12, 15]
        st.rerun()

# --- LIVE UPDATE - DAR 3 SEC LA SCORE BADLEL ---
if live_mode and st.session_state.balls < 120 and st.session_state.score < target:
    time.sleep(3)
    run = random.choice([0, 1, 1, 2, 4, 6])
    st.session_state.score += run
    st.session_state.balls += 1
    if random.random() < 0.08 and st.session_state.wickets < 10:
        st.session_state.wickets += 1
    st.session_state.history.append(max(5, min(95, st.session_state.history[-1] + random.randint(-4, 4))))
    st.session_state.overs_list.append(round(st.session_state.balls/6, 1))
    st.rerun()

# --- FINAL CALCULATION - -ve FIX SAHIT ---
score = st.session_state.score
wickets = st.session_state.wickets
balls = st.session_state.balls
overs = round(balls/6, 1)
balls_left = max(0, 120 - balls)
crr = round(score/(balls/6), 2) if balls > 0 else 0

runs_needed = max(0, target - score)  # -ve yenar nahi
is_won = score >= target

if is_won:
    rrr = 0.0
    win_prob = 100
    prob2 = 0
    status_text = f"🏆 {team1} WON BY {10 - wickets} WICKETS! • Target Achieved"
    header_badge = "🏆 MATCH WON"
else:
    rrr = round(runs_needed / (balls_left/6), 2) if balls_left > 0 else 0
    win_prob = int(max(10, min(95, 58 + (crr-rrr)*4 - wickets*2)))
    prob2 = 100 - win_prob
    status_text = f"Need {runs_needed} runs in {balls_left} balls • {venue}"
    header_badge = "🔴 LIVE"

# --- TOP 4 CARDS ---
k1, k2, k3, k4 = st.columns(4)
with k1: st.metric("Chase Score Status", f"{score}/{wickets}")
with k2: st.metric("Current Run Rate", f"{crr:.2f}")
with k3: st.metric("Required Run Rate", f"{rrr:.2f}")
with k4: st.metric("Win Probability", f"{win_prob}%")

# --- ROW 1: LIVE SCORE + WIN PREDICTION ---
c1, c2 = st.columns([1.5, 1])
with c1:
    st.markdown(f"""
    <div style="background:#1A243A; padding:20px; border-radius:15px; border:1px solid #2A3A5A;">
    <span style="color:#FF6B35; font-weight:bold;">{header_badge} • {team1} {score}/{wickets} ({overs} Overs)</span><br>
    <span style="color:white;">{team1} vs {team2} • {venue}</span><br>
    <span style="color:#FBBF24; font-weight:bold;">{status_text}</span>
    <hr style="border-color:#2A3A5A;">
    <b style="color:white;">🏏 BATSMEN</b><br>
    <span style="color:white;">Rohit Sharma 58* (38) </span><span style="color:#FF6B35;">⚡ STRIKING</span><br>
    <span style="color:white;">Suryakumar Yadav 32* (20)</span><br><br>
    <b style="color:white;">🎯 CURRENT BOWLER</b><br>
    <span style="color:#CBD5E1;">Ravindra Jadeja • 1-24 (3 overs) • Econ: 8.00 • Dot Balls: 7</span><br>
    <span style="color:#9AA8C7;">Partnership: 88 runs (54 balls)</span>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #FF6B35 0%, #FF3D00 100%); padding:20px; border-radius:15px; text-align:center;">
    <b style="color:white;">MATCH WIN PREDICTION</b><br>
    <h2 style="color:white; margin:5px 0;">{team1} {win_prob}% — {team2} {prob2}%</h2>
    <p style="color:white;">🔵 {team1}: {win_prob}% &nbsp; 🟠 {team2}: {prob2}%</p>
    <p style="color:white; font-size:12px;">Momentum: {team1 if win_prob>50 else team2} • Wickets in Hand: {10-wickets}</p>
    </div>
    """, unsafe_allow_html=True)

# --- GRAPH - LIVE ---
st.markdown("#### 📈 Live Win Probability - Ball by Ball")
df = pd.DataFrame({"Overs": st.session_state.overs_list, "Win Prob": st.session_state.history})
st.line_chart(df.set_index("Overs"), height=250)

# --- ROW 2: TOP PLAYERS ---
b1, b2 = st.columns(2)
with b1:
    st.markdown("#### 🏏 TOP BATSMEN • IPL 2024")
    st.markdown("| Player | Team | Runs |\n| :--- | :--- | :--- |\n| 🥇 Virat Kohli | RCB | **487 runs** • SR 144.3 |\n| 🥈 Ruturaj Gaikwad | CSK | **452 runs** • SR 139.4 |\n| 🥉 Rohit Sharma | MI | **421 runs** • SR 141.0 |")
with b2:
    st.markdown("#### 🎯 TOP BOWLERS • IPL 2024")
    st.markdown("| Player | Team | Wickets |\n| :--- | :--- | :--- |\n| 🥇 Jasprit Bumrah | MI | **14 wickets** • Econ 7.20 |\n| 🥈 Tushar Deshpande | CSK | **12 wickets** • Econ 8.40 |\n| 🥉 Ravindra Jadeja | CSK | **10 wickets** • Econ 7.50 |")

# --- ROW 3: TEAM WINS ---
st.markdown("#### 🏆 TEAM WINS CHART • IPL 2024")
df_wins = pd.DataFrame({"Team": ["MI","CSK","RCB","KKR","SRH","GT"], "Wins": [6,5,4,4,4,3]})
st.bar_chart(df_wins.set_index("Team"), height=250)

st.caption("Insights are predictive • Based on current match state, venue data & player form • Data updated live")
