import streamlit as st
import pandas as pd
import time
import random

st.set_page_config(page_title="IPL - Live Pro", layout="wide", initial_sidebar_state="collapsed")

# --- MOBILE + THEME ---
st.markdown("""
<style>
.stApp { background-color: #0E1628; }
h1,h2,h3,h4,p,span { color: white !important; }
@media (max-width: 768px) {
  div[data-testid="stHorizontalBlock"] { flex-direction: column !important; }
  div[data-testid="stMetric"] { padding: 8px !important; }
}
section[data-testid="stSidebar"] label, section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] span { color: white !important; }
section[data-testid="stSidebar"] { background: linear-gradient(180deg, #1E1B4B 0%, #0E1628 100%) !important; border-right: 3px solid #FF6B35 !important; }
div[data-testid="stRadio"] label { color: white !important; font-weight: bold !important; }
div[data-testid="stRadio"] div[role="radiogroup"] label { background-color: #1A243A !important; padding: 6px 12px; border-radius: 20px; border: 1px solid #2A3A5A; margin: 2px; }
div[data-testid="stNumberInput"] > div > div > input { background-color: #1A243A !important; color: white !important; border: 1px solid #FF6B35 !important; }
div[data-testid="stNumberInput"] button { background-color: #FF6B35 !important; color: white !important; }
</style>
""", unsafe_allow_html=True)

PLAYERS = {
    "MI": ["Rohit Sharma","Ryan Rickelton","Tilak Varma","Suryakumar Yadav","Hardik Pandya","Naman Dhir","Deepak Chahar","Trent Boult","Jasprit Bumrah","Karn Sharma","Mitchell Santner"],
    "CSK": ["Ruturaj Gaikwad","Devon Conway","Shivam Dube","Ravindra Jadeja","MS Dhoni","Ravichandran Ashwin","Noor Ahmad","Matheesha Pathirana","Khaleel Ahmed","Rahul Tripathi","Vijay Shankar"],
    "RCB": ["Virat Kohli","Phil Salt","Devdutt Padikkal","Rajat Patidar","Liam Livingstone","Krunal Pandya","Tim David","Bhuvneshwar Kumar","Josh Hazlewood","Yash Dayal","Suyash Sharma"],
    "KKR": ["Quinton de Kock","Ajinkya Rahane","Rinku Singh","Andre Russell","Sunil Narine","Varun Chakravarthy","Harshit Rana","Venkatesh Iyer","Ramandeep Singh","Anrich Nortje","Vaibhav Arora"],
    "SRH": ["Travis Head","Abhishek Sharma","Ishan Kishan","Heinrich Klaasen","Nitish Kumar Reddy","Pat Cummins","Mohammed Shami","Harshal Patel","Rahul Chahar","Abhinav Manohar","Aniket Verma"]
}
BOWLERS = {"MI":("Jasprit Bumrah","1-24 (3 ov) • Econ 7.20"),"CSK":("Ravindra Jadeja","1-24 (3 ov) • Econ 8.00"),"RCB":("Josh Hazlewood","2-28 (4 ov) • Econ 7.00"),"KKR":("Varun Chakravarthy","2-22 (4 ov) • Econ 5.50"),"SRH":("Pat Cummins","1-32 (4 ov) • Econ 8.00")}

COMMENTARY_POOL = [
    "4! Khup sundar cover drive! Ball boundary baher!",
    "6! GAGANBHEDI SIX! Ball stadium baher gela!",
    "1 run, changli running between wickets!",
    "DOT BALL! Bowler cha pressure vadhatoy!",
    "2 runs! Fielder ne changli fielding keli!",
    "WICKET! Motha dhakka! Crowd shant zala!",
    "4! Edgy aani ball slip madhun gela!",
    "6! Slog sweep - ekdam clean hit!"
]

# --- SESSION FIX - JUNYA SESSION SATHI PAN CHALEL ---
if "score" not in st.session_state:
    st.session_state.score = 142
    st.session_state.wickets = 4
    st.session_state.balls = 92
    st.session_state.history = [72,65,68,60,62]
    st.session_state.overs_list = [5,8,10,12,15]

# HA NAVIN 3 LINE - HECH MAIN FIX AHE
if "commentary" not in st.session_state:
    st.session_state.commentary = [
        "15.2 ov: Rohit Sharma ne 4 marla! 🔥",
        "15.1 ov: Dot ball, Jadeja cha pressure!",
        "15.0 ov: 6! Suryakumar cha motha six!"
    ]
  # Juna: for c in st.session_state.commentary:
# Navin:
for c in st.session_state.get("commentary", ["Live Commentary yetay..."]):
st.markdown("### 🏏 IPL • Live Pro Dashboard")

with st.sidebar:
    st.markdown("### 🎛️ Match Controller")
    live_mode = st.toggle("🔴 LIVE MODE", value=True)
    st.markdown("**Batting Team**")
    team1 = st.radio("Batting", ["MI","CSK","RCB","KKR","SRH"], horizontal=True, label_visibility="collapsed")
    st.markdown("**Bowling Team**")
    team2 = st.radio("Bowling", ["CSK","MI","RCB","KKR","SRH"], horizontal=True, label_visibility="collapsed")
    target = st.number_input("Target", value=191)
    st.markdown("**Venue**")
    venue = st.radio("Venue", ["Wankhede","Chepauk","Eden Gardens"], horizontal=True, label_visibility="collapsed")
    if st.button("🔄 Reset Match"):
        st.session_state.score=142; st.session_state.wickets=4; st.session_state.balls=92
        st.session_state.history=[72,65,68,60,62]; st.session_state.overs_list=[5,8,10,12,15]
        st.session_state.commentary=["15.2 ov: Rohit Sharma ne 4 marla! 🔥"]
        st.rerun()

# --- 1. LIVE + COMMENTARY ---
if live_mode and st.session_state.balls < 120 and st.session_state.score < target:
    time.sleep(3)
    run = random.choice([0,1,1,2,4,6]); is_out = random.random() < 0.08
    st.session_state.score += run; st.session_state.balls += 1
    if is_out and st.session_state.wickets < 10: st.session_state.wickets += 1
    st.session_state.history.append(max(5,min(95,st.session_state.history[-1]+random.randint(-4,4))))
    st.session_state.overs_list.append(round(st.session_state.balls/6,1))
    ov = round(st.session_state.balls/6,1)
    bat = PLAYERS[team1][0]
    if is_out: msg = f"{ov} ov: WICKET! {bat} OUT! 😱"
    elif run==6: msg = f"{ov} ov: 6! {bat} cha GAGANBHEDI SIX! 🔥"
    elif run==4: msg = f"{ov} ov: 4! {bat} cha sundar cover drive! 👏"
    elif run==0: msg = f"{ov} ov: DOT! Bowler cha pressure!"
    else: msg = f"{ov} ov: {run} run, changli running!"
    st.session_state.commentary.insert(0, msg)
    st.session_state.commentary = st.session_state.commentary[:6]
    st.rerun()

score=st.session_state.score; wickets=st.session_state.wickets; balls=st.session_state.balls
overs=round(balls/6,1); balls_left=max(0,120-balls); crr=round(score/(balls/6),2) if balls>0 else 0
runs_needed=max(0,target-score); is_won=score>=target
if is_won: rrr=0.0; win_prob=100; prob2=0; status_text=f"🏆 {team1} WON BY {10-wickets} WICKETS!"; header_badge="🏆 MATCH WON"
else:
    rrr=round(runs_needed/(balls_left/6),2) if balls_left>0 else 0
    win_prob=int(max(10,min(95,58+(crr-rrr)*4-wickets*2))); prob2=100-win_prob
    status_text=f"Need {runs_needed} runs in {balls_left} balls • {venue}"; header_badge="🔴 LIVE"

bat1=PLAYERS[team1][0]; bat2=PLAYERS[team1][3]; bowler_name,bowler_stat=BOWLERS[team2]

k1,k2,k3,k4=st.columns(4)
with k1: st.metric("Score", f"{score}/{wickets}")
with k2: st.metric("CRR", f"{crr:.2f}")
with k3: st.metric("RRR", f"{rrr:.2f}")
with k4: st.metric("Win %", f"{win_prob}%")

c1,c2=st.columns([1.5,1])
with c1:
    st.markdown(f"""<div style="background:#1A243A; padding:20px; border-radius:15px; border:1px solid #2A3A5A;">
    <span style="color:#FF6B35; font-weight:bold;">{header_badge} • {team1} {score}/{wickets} ({overs} Overs)</span><br>
    <span style="color:white;">{team1} vs {team2} • {venue}</span><br>
    <span style="color:#FBBF24; font-weight:bold;">{status_text}</span><hr style="border-color:#2A3A5A;">
    <b style="color:white;">🏏 {bat1} 58* (38) ⚡ STRIKING</b><br><span style="color:white;">{bat2} 32* (20)</span><br><br>
    <b style="color:white;">🎯 {bowler_name} • {bowler_stat}</b></div>""", unsafe_allow_html=True)
with c2:
    st.markdown(f"""<div style="background: linear-gradient(135deg,#FF6B35,#FF3D00); padding:20px; border-radius:15px; text-align:center;">
    <b style="color:white;">MATCH WIN PREDICTION</b><h2 style="color:white;">{team1} {win_prob}% — {team2} {prob2}%</h2></div>""", unsafe_allow_html=True)

# --- 1. LIVE COMMENTARY FEED ---
st.markdown("#### 🎙️ Live Commentary")
for c in st.session_state.commentary:
    st.markdown(f"<div style='background:#1A243A; padding:8px 12px; border-radius:8px; margin-bottom:4px; border-left:3px solid #FF6B35; color:white;'>{c}</div>", unsafe_allow_html=True)

st.markdown("#### 📈 Live Win Probability")
n=min(len(st.session_state.overs_list),len(st.session_state.history))
df=pd.DataFrame({"Overs":st.session_state.overs_list[:n],"Win Prob":st.session_state.history[:n]})
st.line_chart(df.set_index("Overs"), height=220)

# --- 2. POINTS TABLE + PLAYOFF PREDICTOR ---
st.markdown("#### 🏆 Points Table • IPL 2025")
st.markdown("""
<table style="width:100%; border-collapse:collapse; background:#1A243A; border-radius:10px; overflow:hidden;">
<tr style="background:#FF6B35;"><th style="color:white; padding:8px;">Pos</th><th style="color:white; padding:8px; text-align:left;">Team</th><th style="color:white; padding:8px;">P</th><th style="color:white; padding:8px;">W</th><th style="color:white; padding:8px;">Pts</th><th style="color:white; padding:8px;">Playoff Chance</th></tr>
<tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px; text-align:center;">1</td><td style="color:white; padding:8px;"><b>KKR</b></td><td style="color:white; padding:8px; text-align:center;">11</td><td style="color:white; padding:8px; text-align:center;">8</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>18</b></td><td style="color:#34D399; padding:8px;">🟢 92% - Qualified!</td></tr>
<tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px; text-align:center;">2</td><td style="color:white; padding:8px;"><b>SRH</b></td><td style="color:white; padding:8px; text-align:center;">11</td><td style="color:white; padding:8px; text-align:center;">7</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>16</b></td><td style="color:#34D399; padding:8px;">🟢 85% - Almost In</td></tr>
<tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px; text-align:center;">3</td><td style="color:white; padding:8px;"><b>RCB</b></td><td style="color:white; padding:8px; text-align:center;">11</td><td style="color:white; padding:8px; text-align:center;">6</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>14</b></td><td style="color:#FBBF24; padding:8px;">🟡 68% - Fight</td></tr>
<tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px; text-align:center;">4</td><td style="color:white; padding:8px;"><b>CSK</b></td><td style="color:white; padding:8px; text-align:center;">11</td><td style="color:white; padding:8px; text-align:center;">6</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>13</b></td><td style="color:#FBBF24; padding:8px;">🟡 62% - Fight</td></tr>
<tr><td style="color:white; padding:8px; text-align:center;">5</td><td style="color:white; padding:8px;"><b>MI</b></td><td style="color:white; padding:8px; text-align:center;">11</td><td style="color:white; padding:8px; text-align:center;">5</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>11</b></td><td style="color:#FB7185; padding:8px;">🔴 35% - Must Win All</td></tr>
</table>
""", unsafe_allow_html=True)

# --- TOP PLAYERS - COLOUR FIX ---
b1,b2=st.columns(2)
with b1:
    st.markdown("#### 🏏 TOP BATSMEN")
    st.markdown("""<table style="width:100%; background:#1A243A; border-collapse:collapse; border-radius:10px; overflow:hidden;">
    <tr style="background:#FF6B35;"><th style="color:white; padding:8px; text-align:left;">Player</th><th style="color:white; padding:8px;">Team</th><th style="color:white; padding:8px;">Runs</th></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">🥇 <b>Virat Kohli</b></td><td style="color:#38BDF8; padding:8px; text-align:center;">RCB</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>487</b></td></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">🥈 <b>Travis Head</b></td><td style="color:#FB923C; padding:8px; text-align:center;">SRH</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>465</b></td></tr>
    <tr><td style="color:white; padding:8px;">🥉 <b>Ruturaj Gaikwad</b></td><td style="color:#FACC15; padding:8px; text-align:center;">CSK</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>452</b></td></tr>
    </table>""", unsafe_allow_html=True)
with b2:
    st.markdown("#### 🎯 TOP BOWLERS")
    st.markdown("""<table style="width:100%; background:#1A243A; border-collapse:collapse; border-radius:10px; overflow:hidden;">
    <tr style="background:#2563EB;"><th style="color:white; padding:8px; text-align:left;">Player</th><th style="color:white; padding:8px;">Team</th><th style="color:white; padding:8px;">Wkts</th></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">🥇 <b>Jasprit Bumrah</b></td><td style="color:#60A5FA; padding:8px; text-align:center;">MI</td><td style="color:#34D399; padding:8px; text-align:center;"><b>14</b></td></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">🥈 <b>Varun Chakravarthy</b></td><td style="color:#A78BFA; padding:8px; text-align:center;">KKR</td><td style="color:#34D399; padding:8px; text-align:center;"><b>13</b></td></tr>
    <tr><td style="color:white; padding:8px;">🥉 <b>Pat Cummins</b></td><td style="color:#FB923C; padding:8px; text-align:center;">SRH</td><td style="color:#34D399; padding:8px; text-align:center;"><b>12</b></td></tr>
    </table>""", unsafe_allow_html=True)

with st.expander(f"📋 Full Squad - {team1} vs {team2}"):
    st.write(f"**{team1}:** {', '.join(PLAYERS[team1])}")
    st.write(f"**{team2}:** {', '.join(PLAYERS[team2])}")

st.caption("✅ 1. Live Commentary • 2. Points Table • 3. Mobile Friendly • Made for Streamlit")
