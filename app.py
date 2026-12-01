import streamlit as st
import pandas as pd
import time
import random

st.set_page_config(page_title="IPL - Live Predictive Engine", layout="wide")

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

# --- SARV TEAM CHE KHARE PLAYERS ---
PLAYERS = {
    "MI": ["Rohit Sharma", "Ryan Rickelton", "Tilak Varma", "Suryakumar Yadav", "Hardik Pandya", "Naman Dhir", "Deepak Chahar", "Trent Boult", "Jasprit Bumrah", "Karn Sharma", "Mitchell Santner"],
    "CSK": ["Ruturaj Gaikwad", "Devon Conway", "Shivam Dube", "Ravindra Jadeja", "MS Dhoni", "Ravichandran Ashwin", "Noor Ahmad", "Matheesha Pathirana", "Khaleel Ahmed", "Rahul Tripathi", "Vijay Shankar"],
    "RCB": ["Virat Kohli", "Phil Salt", "Devdutt Padikkal", "Rajat Patidar", "Liam Livingstone", "Krunal Pandya", "Tim David", "Bhuvneshwar Kumar", "Josh Hazlewood", "Yash Dayal", "Suyash Sharma"],
    "KKR": ["Quinton de Kock", "Ajinkya Rahane", "Rinku Singh", "Andre Russell", "Sunil Narine", "Varun Chakravarthy", "Harshit Rana", "Venkatesh Iyer", "Ramandeep Singh", "Anrich Nortje", "Vaibhav Arora"],
    "SRH": ["Travis Head", "Abhishek Sharma", "Ishan Kishan", "Heinrich Klaasen", "Nitish Kumar Reddy", "Pat Cummins", "Mohammed Shami", "Harshal Patel", "Rahul Chahar", "Abhinav Manohar", "Aniket Verma"]
}
BOWLERS = {
    "MI": ("Jasprit Bumrah", "1-24 (3 overs) • Econ 7.20"),
    "CSK": ("Ravindra Jadeja", "1-24 (3 overs) • Econ 8.00"),
    "RCB": ("Josh Hazlewood", "2-28 (4 overs) • Econ 7.00"),
    "KKR": ("Varun Chakravarthy", "2-22 (4 overs) • Econ 5.50"),
    "SRH": ("Pat Cummins", "1-32 (4 overs) • Econ 8.00")
}

if "score" not in st.session_state:
    st.session_state.score = 142
    st.session_state.wickets = 4
    st.session_state.balls = 92
    st.session_state.history = [72, 65, 68, 60, 62]
    st.session_state.overs_list = [5, 8, 10, 12, 15]

st.markdown("### 🏏 IPL • Live Predictive Engine & Analytics Dashboard")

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

# --- LIVE UPDATE ---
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

score = st.session_state.score
wickets = st.session_state.wickets
balls = st.session_state.balls
overs = round(balls/6, 1)
balls_left = max(0, 120 - balls)
crr = round(score/(balls/6), 2) if balls > 0 else 0
runs_needed = max(0, target - score)
is_won = score >= target
if is_won:
    rrr = 0.0; win_prob = 100; prob2 = 0
    status_text = f"🏆 {team1} WON BY {10 - wickets} WICKETS!"
    header_badge = "🏆 MATCH WON"
else:
    rrr = round(runs_needed / (balls_left/6), 2) if balls_left > 0 else 0
    win_prob = int(max(10, min(95, 58 + (crr-rrr)*4 - wickets*2))); prob2 = 100 - win_prob
    status_text = f"Need {runs_needed} runs in {balls_left} balls • {venue}"
    header_badge = "🔴 LIVE"

# --- DYNAMIC BATSMEN - TEAM NUSAR KHARE NAV ---
bat1 = PLAYERS[team1][0]
bat2 = PLAYERS[team1][3]
bowler_name, bowler_stat = BOWLERS[team2]

k1, k2, k3, k4 = st.columns(4)
with k1: st.metric("Chase Score Status", f"{score}/{wickets}")
with k2: st.metric("Current Run Rate", f"{crr:.2f}")
with k3: st.metric("Required Run Rate", f"{rrr:.2f}")
with k4: st.metric("Win Probability", f"{win_prob}%")

c1, c2 = st.columns([1.5, 1])
with c1:
    st.markdown(f"""
    <div style="background:#1A243A; padding:20px; border-radius:15px; border:1px solid #2A3A5A;">
    <span style="color:#FF6B35; font-weight:bold;">{header_badge} • {team1} {score}/{wickets} ({overs} Overs)</span><br>
    <span style="color:white;">{team1} vs {team2} • {venue}</span><br>
    <span style="color:#FBBF24; font-weight:bold;">{status_text}</span>
    <hr style="border-color:#2A3A5A;">
    <b style="color:white;">🏏 BATSMEN - {team1}</b><br>
    <span style="color:white;">{bat1} 58* (38) </span><span style="color:#FF6B35;">⚡ STRIKING</span><br>
    <span style="color:white;">{bat2} 32* (20)</span><br><br>
    <b style="color:white;">🎯 CURRENT BOWLER - {team2}</b><br>
    <span style="color:#CBD5E1;">{bowler_name} • {bowler_stat}</span><br>
    <span style="color:#9AA8C7;">Playing XI: {', '.join(PLAYERS[team1][:5])}...</span>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #FF6B35 0%, #FF3D00 100%); padding:20px; border-radius:15px; text-align:center;">
    <b style="color:white;">MATCH WIN PREDICTION</b><br>
    <h2 style="color:white;">{team1} {win_prob}% — {team2} {prob2}%</h2>
    <p style="color:white;">🔵 {team1}: {win_prob}% &nbsp; 🟠 {team2}: {prob2}%</p>
    </div>
    """, unsafe_allow_html=True)

# --- GRAPH FIX - LENGTH MISMATCH HONAR NAHI ---
st.markdown("#### 📈 Live Win Probability - Ball by Ball")
n = min(len(st.session_state.overs_list), len(st.session_state.history))
df = pd.DataFrame({"Overs": st.session_state.overs_list[:n], "Win Prob": st.session_state.history[:n]})
st.line_chart(df.set_index("Overs"), height=250)


# --- TOP PLAYERS - ATA NAV WHITE + COLOURFUL DISEL ---
b1, b2 = st.columns(2)

with b1:
    st.markdown("#### 🏏 TOP BATSMEN • IPL 2024")
    st.markdown("""
    <table style="width:100%; border-collapse:collapse; background:#1A243A; border-radius:10px; overflow:hidden;">
    <tr style="background:#FF6B35;"><th style="color:white; padding:8px; text-align:left;">Player</th><th style="color:white; padding:8px;">Team</th><th style="color:white; padding:8px;">Runs</th></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">🥇 <b>Virat Kohli</b></td><td style="color:#38BDF8; padding:8px; text-align:center;">RCB</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>487</b> • SR 144.3</td></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">🥈 <b>Travis Head</b></td><td style="color:#FB923C; padding:8px; text-align:center;">SRH</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>465</b> • SR 156.2</td></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">🥉 <b>Ruturaj Gaikwad</b></td><td style="color:#FACC15; padding:8px; text-align:center;">CSK</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>452</b> • SR 139.4</td></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">4️⃣ <b>Suryakumar Yadav</b></td><td style="color:#60A5FA; padding:8px; text-align:center;">MI</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>421</b> • SR 141.0</td></tr>
    <tr><td style="color:white; padding:8px;">5️⃣ <b>Rinku Singh</b></td><td style="color:#A78BFA; padding:8px; text-align:center;">KKR</td><td style="color:#FBBF24; padding:8px; text-align:center;"><b>398</b> • SR 148.5</td></tr>
    </table>
    """, unsafe_allow_html=True)

with b2:
    st.markdown("#### 🎯 TOP BOWLERS • IPL 2024")
    st.markdown("""
    <table style="width:100%; border-collapse:collapse; background:#1A243A; border-radius:10px; overflow:hidden;">
    <tr style="background:#2563EB;"><th style="color:white; padding:8px; text-align:left;">Player</th><th style="color:white; padding:8px;">Team</th><th style="color:white; padding:8px;">Wickets</th></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">🥇 <b>Jasprit Bumrah</b></td><td style="color:#60A5FA; padding:8px; text-align:center;">MI</td><td style="color:#34D399; padding:8px; text-align:center;"><b>14</b> • Econ 7.20</td></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">🥈 <b>Varun Chakravarthy</b></td><td style="color:#A78BFA; padding:8px; text-align:center;">KKR</td><td style="color:#34D399; padding:8px; text-align:center;"><b>13</b> • Econ 6.80</td></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">🥉 <b>Pat Cummins</b></td><td style="color:#FB923C; padding:8px; text-align:center;">SRH</td><td style="color:#34D399; padding:8px; text-align:center;"><b>12</b> • Econ 8.10</td></tr>
    <tr style="border-bottom:1px solid #2A3A5A;"><td style="color:white; padding:8px;">4️⃣ <b>Ravindra Jadeja</b></td><td style="color:#FACC15; padding:8px; text-align:center;">CSK</td><td style="color:#34D399; padding:8px; text-align:center;"><b>10</b> • Econ 7.50</td></tr>
    <tr><td style="color:white; padding:8px;">5️⃣ <b>Josh Hazlewood</b></td><td style="color:#38BDF8; padding:8px; text-align:center;">RCB</td><td style="color:#34D399; padding:8px; text-align:center;"><b>10</b> • Econ 7.90</td></tr>
    </table>
    """, unsafe_allow_html=True)

# --- FULL SQUAD - KHALI DAKHAVLA ---
with st.expander(f"📋 Full Playing XI - {team1} vs {team2}"):
    st.write(f"**{team1}:** {', '.join(PLAYERS[team1])}")
    st.write(f"**{team2}:** {', '.join(PLAYERS[team2])}")

st.caption("Insights are predictive • Based on current match state, venue data & player form")
