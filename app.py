import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="IPL - Cricbuzz Analytics Dashboard", layout="wide")

# --- DARK CRICBUZZ THEME ---
st.markdown("""
<style>
.stApp { background-color: #0E1628; color: white; }
h1,h2,h3 { color: white !important; }
div[data-testid="stMetric"] { background-color: #1A243A; border-radius: 12px; padding: 10px; border: 1px solid #2A3A5A; }
div[data-testid="stMetricLabel"] { color: #9AA8C7 !important; }
div[data-testid="stMetricValue"] { color: white !important; }
</style>
""", unsafe_allow_html=True)

# --- HEADER - PHOTO SARKHA ---
col_h1, col_h2 = st.columns([4,1])
with col_h1:
    st.markdown("### 🏏 IPL • Cricbuzz Analytics Dashboard")
    st.caption("IPL 2024 • Updated 2 mins ago • LIVE")
with col_h2:
    st.success("● LIVE")

# --- CONTROLS - TUZE PAHILE INPUTS ---
with st.sidebar:
    st.markdown("### Match Controller Layer")
    team1 = st.selectbox("Batting Team", ["MI","CSK","RCB","KKR","SRH"])
    team2 = st.selectbox("Bowling Team", ["CSK","MI","RCB","KKR","SRH"])
    score = st.number_input("Current Score", value=142)
    wickets = st.number_input("Wickets", value=4)
    overs = st.number_input("Overs", value=15.2)
    target = st.number_input("Target", value=191)
    venue = st.selectbox("Venue", ["Wankhede Stadium","Chepauk","Eden Gardens"])

# --- CALCULATION ---
balls_bowled = int(overs*6)
balls_left = 120 - balls_bowled
crr = round(score/overs, 2) if overs>0 else 0
rrr = round((target-score)/(balls_left/6), 2) if balls_left>0 else 0
win_prob = int(max(10, min(90, 58 + (crr-rrr)*4 - wickets*2)))
prob2 = 100 - win_prob

# --- ROW 1: LIVE SCORE + WIN PREDICTION ---
c1, c2 = st.columns([1.5, 1])

with c1:
    st.markdown(f"""
    <div style="background:#1A243A; padding:20px; border-radius:15px;">
    <span style="color:#FF6B35;">LIVE SCORE • Match 42</span><br>
    <span style="color:grey;">{team1} vs {team2} • {venue} • Today, 7:30 PM IST</span>
    <h1 style="font-size:50px; margin:0;">{team1} {score}/{wickets}</h1>
    <p>({overs} / 20 overs) • Run Rate: {crr} • Required Run Rate: {rrr}</p>
    <p style="color:#FFB300;">● {team2} Bowling • Target: {target}</p>
    <hr>
    <b>BATSMEN</b><br>
    🏏 Rohit Sharma 58* (38) <span style="color:#FF6B35;">STRIKING</span><br>
    🏏 Suryakumar Yadav 32* (20)<br><br>
    <b>CURRENT BOWLER</b><br>
    🎯 Ravindra Jadeja • 1-24 (3 overs) • Econ: 8.00 • Dot Balls: 7<br>
    Partnership: 88 runs (54 balls) • 61 rpo
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div style="background:#1A243A; padding:20px; border-radius:15px; text-align:center;">
    <b>MATCH WIN PREDICTION</b><br>
    <h2 style="color:#FF6B35;">{team1} {win_prob}% — {team2} {prob2}%</h2>
    <p>🔵 {team1} Win Probability: {win_prob}%<br>🟠 {team2} Win Probability: {prob2}%</p>
    <p style="color:grey; font-size:12px;">Momentum: {team1} • Wickets in Hand: {team1} 6 • Venue Avg 1st Inns: 180</p>
    </div>
    """, unsafe_allow_html=True)
    # Win Probability Trend Graph
    df_trend = pd.DataFrame({"Overs":[5,8,10,12,15], "Win Prob":[72,65,68,60,win_prob]})
    fig = px.area(df_trend, x="Overs", y="Win Prob", title="Win Probability Trend")
    fig.update_layout(paper_bgcolor="#1A243A", plot_bgcolor="#1A243A", font_color="white", height=180)
    st.plotly_chart(fig, use_container_width=True)

# --- ROW 2: TOP BATSMEN + TOP BOWLERS ---
b1, b2 = st.columns(2)

with b1:
    st.markdown("#### TOP BATSMEN • IPL 2024")
    st.markdown("""
    | Player | Team | Runs |
    | :--- | :--- | :--- |
    | 🥇 Virat Kohli | RCB | **487 runs** • SR 144.3 |
    | 🥈 Ruturaj Gaikwad | CSK | **452 runs** • SR 139.4 |
    | 🥉 Rohit Sharma | MI | **421 runs** • SR 141.0 |
    """)

with b2:
    st.markdown("#### TOP BOWLERS • IPL 2024")
    st.markdown("""
    | Player | Team | Wickets |
    | :--- | :--- | :--- |
    | 🥇 Jasprit Bumrah | MI | **14 wickets** • Econ 7.20 |
    | 🥈 Tushar Deshpande | CSK | **12 wickets** • Econ 8.40 |
    | 🥉 Ravindra Jadeja | CSK | **10 wickets** • Econ 7.50 |
    """)

# --- ROW 3: TEAM WINS CHART ---
st.markdown("#### TEAM WINS CHART • IPL 2024")
df_wins = pd.DataFrame({
    "Team": ["MI","CSK","RCB","KKR","SRH","GT"],
    "Wins": [6,5,4,4,4,3]
})
fig2 = px.bar(df_wins, x="Team", y="Wins", color="Team", text="Wins", title="Wins so far this season")
fig2.update_layout(paper_bgcolor="#1A243A", plot_bgcolor="#1A243A", font_color="white", height=280, showlegend=False)
st.plotly_chart(fig2, use_container_width=True)

st.caption("Insights are predictive and based on current match state, historical venue data & player form • Data updated live")
