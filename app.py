import streamlit as st

st.set_page_config(page_title="BallCast AI - Cricbuzz Style", page_icon="🏏", layout="centered")

# --- CRICBUZZ STYLE - PAHILA SARKHACH FAKT LOOK NAVIN ---
st.markdown("""
<style>
.stApp { background-color: #E8E8E8; }
.header { background-color: #009270; padding: 12px; border-radius: 10px; text-align: center; color: white; }
.header h1 { color: white !important; margin: 0; font-size: 32px !important; }
.header p { margin: 0; font-size: 14px; opacity: 0.9; }
.score-card { background-color: white; padding: 15px; border-radius: 10px; border-left: 5px solid #009270; margin-top: 10px; }
.stButton > button { background-color: #009270 !important; color: white !important; font-size: 20px !important; font-weight: bold !important; width: 100%; border-radius: 10px; padding: 12px; border: none; }
</style>
""", unsafe_allow_html=True)

# HEADER - CRICBUZZ SARKHA
st.markdown("""
<div class="header">
<h1>🏏 BallCast AI</h1>
<p>Cricket Match Winner Prediction • Live</p>
</div>
""", unsafe_allow_html=True)

teams = ["Mumbai Indians","Chennai Super Kings","Royal Challengers Bengaluru","Kolkata Knight Riders","Sunrisers Hyderabad","Delhi Capitals","Punjab Kings","Rajasthan Royals","Lucknow Super Giants","Gujarat Titans"]

st.markdown("### Match Details")

team1 = st.selectbox("Team 1 (Batting)", teams, index=0)
team2 = st.selectbox("Team 2 (Bowling)", teams, index=1)

# TOSS - PAHILA SARKHACH
toss_winner = st.selectbox("Toss Winner", [team1, team2])
toss_decision = st.selectbox("Toss Decision", ["Bat", "Bowl"])

st.markdown("### Live Score - Cricbuzz Style")

col1, col2 = st.columns(2)
with col1:
    score = st.number_input("Current Score", min_value=0, value=82)
    overs = st.number_input("Overs", min_value=0.0, value=10.0, step=0.1)
with col2:
    wickets = st.number_input("Wickets", min_value=0, max_value=10, value=3)
    target = st.number_input("Target", min_value=0, value=160)

# LIVE SCORECARD PREVIEW
st.markdown(f"""
<div class="score-card">
<b>{team1} : {score}/{wickets} ({overs} Overs)</b><br>
<span style="color:grey;">{team2} vs {team1} • Need {target-score} runs • Toss: {toss_winner} won toss & chose to {toss_decision}</span>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

if st.button("🔮 Predict Winner"):
    balls_left = max(1, 120 - int(overs*6))
    crr = score / max(1, overs) if overs > 0 else 0
    rrr = (target - score) / (balls_left/6) if balls_left > 0 else 0
    win_prob = int(max(10, min(90, 58 + (crr-rrr)*4 - wickets*2 + (5 if toss_winner == team1 else -5))))
    winner = team1 if win_prob >= 50 else team2
    prob = max(win_prob, 100-win_prob)

    st.markdown(f"### 🏆 {winner} Jinkel - {prob}% Chance")
    st.progress(prob/100)
    st.write(f"**CRR:** {crr:.2f} | **RRR:** {rrr:.2f} | **Runs Needed:** {target-score} in {balls_left} balls")
    st.balloons()
    st.success(f"{team1} vs {team2} - Prediction Done!")
