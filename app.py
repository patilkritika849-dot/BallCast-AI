import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="IPL - Cricbuzz Analytics Dashboard", layout="wide")

# --- FIX: LEFT SIDE WHITE BAND KARUN DARK KELA ---
st.markdown("""
<style>
.stApp { background-color: #0E1628; color: white; }
h1,h2,h3,h4,p,span,label { color: white !important; }
/* LEFT SIDEBAR - ATA DARK */
section[data-testid="stSidebar"] { background-color: #0E1628 !important; border-right: 1px solid #1E2A45 !important; }
section[data-testid="stSidebar"] * { color: white !important; }
section[data-testid="stSidebar"] input, section[data-testid="stSidebar"] select, section[data-testid="stSidebar"] div[data-baseweb="select"] { background-color: #1A243A !important; color: white !important; border: 1px solid #2A3A5A !important; }
/* CARDS */
div[data-testid="stMetric"] { background-color: #1A243A !important; border-radius: 12px; padding: 12px; border: 1px solid #2A3A5A; }
div[data-testid="stMetricLabel"] { color: #9AA8C7 !important; }
div[data-testid="stMetricValue"] { color: white !important; }
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
col_h1, col_h2 = st.columns([4,1])
with col_h1:
    st.markdown("### 🏏 IPL • Cricbuzz Analytics Dashboard")
    st.caption("IPL 2024 • Updated 2 mins ago • LIVE")
with col_h2:
    st.markdown('<div style="background:#16A34A; padding:8px; border-radius:20px; text-align:center; color:white; font-weight:bold;">● LIVE</div>', unsafe_allow_html=True)

# --- SIDEBAR - ATA DARK, WHITE NAHI ---
with st.sidebar:
    st.markdown("### 🎛️ Match Controller Layer")
    team1 = st.selectbox("Batting Team", ["MI","CSK","RCB","KKR","SRH"])
    team2 = st.selectbox("Bowling Team", ["CSK","MI","RCB","KKR","SRH"])
    score = st.number_input("Current Score", value=142)
    wickets = st.number_input("Wickets", value=4)
    overs = st.number_input("Overs", value=15.2)
    target = st.number_input("Target", value=191)
    venue = st.selectbox("Venue", ["Wankhede Stadium","Chepauk","Eden Gardens"])
    st.markdown("---")
    st.caption("🟢 Live • Auto-refresh: 5s")

# --- CALCULATION ---
balls_bowled = int(overs*6)
balls_left = 120 - balls_bowled
crr = round(score/overs, 2) if overs>0 else 0
rrr = round((target-score)/(balls_left/6), 2) if balls_left>0 else 0
win_prob = int(max(10, min(90, 58 + (crr-rrr)*4 - wickets*2)))
prob2 = 100 - win_prob

# --- ROW 1 ---
c1, c2 = st.columns([1.5, 1])
with c1:
    st.markdown(f"""
    <div style="background:#1A243A; padding:20px; border-radius:15px; border:1px solid #2A3A5A;">
    <span style="color:#FF6B35; font-weight:bold;">🔴 LIVE SCORE • Match 42</span><br>
    <span style="color:#9AA8C7;">{team1} vs {team2} • {venue} • Today, 7:30 PM IST</span>
    <h1 style="font-size:48px; margin:5px 0; color:white;">{team1} {score}/{wickets}</h1>
    <p style="color:#CBD5E1;">({overs} / 20 overs) • Run Rate: <b style="color:#38BDF8;">{crr}</b> • Required: <b style="color:#FBBF24;">{rrr}</b></p>
    <p style="color:#FBBF24;">● {team2} Bowling • Target: {target}</p>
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
    <div style="background:#1A243A; padding:20px; border-radius:15px; border:1px solid #2A3A5A; text-align:center;">
    <b style="color:white;">MATCH WIN PREDICTION</b><br>
    <h2 style="color:#FF6B35;">{team1} {win_prob}% — {team2} {prob2}%</h2>
    <p style="color:#60A5FA;">🔵 {team1}: {win_prob}%</p>
    <p style="color:#FB923C;">🟠 {team2}: {prob2}%</p>
    <p style="color:#9AA8C7; font-size:12px;">Momentum: {team1} • Wickets in Hand: 6 • Venue Avg: 180</p>
    </div>
    """, unsafe_allow_html=True)
    df_trend = pd.DataFrame({"Overs":[5,8,10,12,15], "Win Prob":[72,65,68,60,win_prob]})
    fig = px.area(df_trend, x="Overs", y="Win Prob", title="Win Probability Trend")
    fig.update_layout(paper_bgcolor="#1A243A", plot_bgcolor="#1A243A", font_color="white", height=180)
    st.plotly_chart(fig, use_container_width=True)

# --- ROW 2 ---
b1, b2 = st.columns(2)
with b1:
    st.markdown("#### 🏏 TOP BATSMEN • IPL 2024")
    st.markdown("""
    | Player | Team | Runs |
    | :--- | :--- | :--- |
    | 🥇 Virat Kohli | RCB | **487 runs** • SR 144.3 |
    | 🥈 Ruturaj Gaikwad | CSK | **452 runs** • SR 139.4 |
    | 🥉 Rohit Sharma | MI | **421 runs** • SR 141.0 |
    """)
with b2:
    st.markdown("#### 🎯 TOP BOWLERS • IPL 2024")
    st.markdown("""
    | Player | Team | Wickets |
    | :--- | :--- | :--- |
    | 🥇 Jasprit Bumrah | MI | **14 wickets** • Econ 7.20 |
    | 🥈 Tushar Deshpande | CSK | **12 wickets** • Econ 8.40 |
    | 🥉 Ravindra Jadeja | CSK | **10 wickets** • Econ 7.50 |
    """)

# --- ROW 3 ---
st.markdown("#### 🏆 TEAM WINS CHART • IPL 2024")
df_wins = pd.DataFrame({"Team": ["MI","CSK","RCB","KKR","SRH","GT"], "Wins": [6,5,4,4,4,3]})
fig2 = px.bar(df_wins, x="Team", y="Wins", color="Team", text="Wins", title="Wins so far this season")
fig2.update_layout(paper_bgcolor="#1A243A", plot_bgcolor="#1A243A", font_color="white", height=280, showlegend=False)
st.plotly_chart(fig2, use_container_width=True)
