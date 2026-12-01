import streamlit as st
import pandas as pd

st.set_page_config(page_title="IPL - Cricbuzz Analytics Dashboard", layout="wide")

# --- FIX 1 + 3: WHITE CURSOR + LEFT CONTRAST ---
st.markdown("""
<style>
.stApp { background-color: #0E1628; color: white; }
h1,h2,h3,h4,p,span,label { color: white !important; }

/* LEFT SIDE - ATA ATTRACTIVE CONTRAST - DARK BLUE + ORANGE BORDER */
section[data-testid="stSidebar"] { 
    background: linear-gradient(180deg, #1E1B4B 0%, #0E1628 100%) !important; 
    border-right: 3px solid #FF6B35 !important; 
}
section[data-testid="stSidebar"] * { color: white !important; }
section[data-testid="stSidebar"] h3 { color: #FF6B35 !important; }

/* FIX 1: WHITE CURSOR / WHITE BUTTON - NUMBER INPUT CHA WHITE PART KADHLA */
input[type="number"] { background-color: #1A243A !important; color: white !important; }
div[data-testid="stNumberInput"] button { background-color: #FF6B35 !important; color: white !important; border: none !important; }
div[data-testid="stNumberInput"] button svg { fill: white !important; }
/* SELECT BOX PAN DARK */
div[data-baseweb="select"] { background-color: #1A243A !important; }
div[data-testid="stSelectbox"] > div { background-color: #1A243A !important; border: 1px solid #FF6B35 !important; }

/* CARDS */
div[data-testid="stMetric"] { background-color: #1A243A !important; border: 1px solid #2A3A5A; }
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.markdown("### 🏏 IPL • Cricbuzz Analytics Dashboard")
st.caption("IPL 2024 • Updated 2 mins ago • LIVE")

# --- SIDEBAR - LEFT SIDE ATA ATTRACTIVE ---
with st.sidebar:
    st.markdown("### 🎛️ Match Controller Layer")
    st.markdown('<div style="background:#FF6B35; padding:8px; border-radius:8px; text-align:center; font-weight:bold; color:white;">🔴 LIVE MATCH</div>', unsafe_allow_html=True)
    st.write("")
    team1 = st.selectbox("Batting Team", ["MI","CSK","RCB","KKR","SRH"])
    team2 = st.selectbox("Bowling Team", ["CSK","MI","RCB","KKR","SRH"])
    score = st.number_input("Current Score", value=142)
    wickets = st.number_input("Wickets", value=4)
    overs = st.number_input("Overs", value=15.2)
    target = st.number_input("Target", value=191)
    venue = st.selectbox("Venue", ["Wankhede Stadium","Chepauk","Eden Gardens"])

# --- CALCULATION ---
balls_left = 120 - int(overs*6)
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
    <span style="color:#9AA8C7;">{team1} vs {team2} • {venue}</span>
    <h1 style="font-size:48px; margin:5px 0;">{team1} {score}/{wickets}</h1>
    <p>({overs} / 20 overs) • Run Rate: <b style="color:#38BDF8;">{crr}</b> • Required: <b style="color:#FBBF24;">{rrr}</b></p>
    <p style="color:#FBBF24;">● {team2} Bowling • Target: {target}</p>
    <hr style="border-color:#2A3A5A;">
    <b>🏏 BATSMEN</b><br>
    Rohit Sharma 58* (38) <span style="color:#FF6B35;">⚡ STRIKING</span><br>
    Suryakumar Yadav 32* (20)<br><br>
    <b>🎯 CURRENT BOWLER</b><br>
    Ravindra Jadeja • 1-24 (3 overs) • Econ: 8.00 • Dot Balls: 7<br>
    Partnership: 88 runs (54 balls)
    </div>
    """, unsafe_allow_html=True)

with c2:
    # --- RIGHT SIDE - CONTRAST COLOUR: ORANGE CARD ---
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #FF6B35 0%, #FF3D00 100%); padding:20px; border-radius:15px; text-align:center;">
    <b style="color:white;">MATCH WIN PREDICTION</b><br>
    <h2 style="color:white; font-size:32px;">{team1} {win_prob}% — {team2} {prob2}%</h2>
    <p style="color:white;">🔵 {team1}: {win_prob}% &nbsp; 🟠 {team2}: {prob2}%</p>
    <p style="color:white; font-size:12px;">Momentum: {team1} • Wickets: 6 • Venue Avg: 180</p>
    </div>
    """, unsafe_allow_html=True)

    # --- FIX 2: GRAPH ATA 100% DISEL - PLOTLY NAHI, SIMPLE CHART ---
    st.markdown("#### 📈 Win Probability Trend")
    df_trend = pd.DataFrame({
        "Overs": [5, 8, 10, 12, 15],
        "Win Prob": [72, 65, 68, 60, win_prob]
    })
    st.line_chart(df_trend.set_index("Overs"), height=180)

# --- ROW 2 ---
b1, b2 = st.columns(2)
with b1:
    st.markdown("#### 🏏 TOP BATSMEN • IPL 2024")
    st.markdown("| Player | Team | Runs |\n| :--- | :--- | :--- |\n| 🥇 Virat Kohli | RCB | **487 runs** • SR 144.3 |\n| 🥈 Ruturaj Gaikwad | CSK | **452 runs** • SR 139.4 |\n| 🥉 Rohit Sharma | MI | **421 runs** • SR 141.0 |")
with b2:
    st.markdown("#### 🎯 TOP BOWLERS • IPL 2024")
    st.markdown("| Player | Team | Wickets |\n| :--- | :--- | :--- |\n| 🥇 Jasprit Bumrah | MI | **14 wickets** • Econ 7.20 |\n| 🥈 Tushar Deshpande | CSK | **12 wickets** • Econ 8.40 |\n| 🥉 Ravindra Jadeja | CSK | **10 wickets** • Econ 7.50 |")

# --- ROW 3 ---
st.markdown("#### 🏆 TEAM WINS CHART • IPL 2024")
df_wins = pd.DataFrame({"Team": ["MI","CSK","RCB","KKR","SRH","GT"], "Wins": [6,5,4,4,4,3]})
st.bar_chart(df_wins.set_index("Team"), height=250)
