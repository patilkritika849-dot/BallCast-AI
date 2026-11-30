import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="BallCast AI", page_icon="🏏")
st.title("🏏 BallCast AI")

# --- 1. LOGO ---
logos = {
 "Mumbai Indians": "💙 MI",
 "Chennai Super Kings": "💛 CSK",
 "Royal Challengers Bengaluru": "❤️ RCB",
 "Kolkata Knight Riders": "💜 KKR",
 "Sunrisers Hyderabad": "🧡 SRH",
 "Delhi Capitals": "💙 DC",
 "Punjab Kings": "❤️ PBKS",
 "Rajasthan Royals": "🩷 RR",
 "Lucknow Super Giants": "🩵 LSG",
 "Gujarat Titans": "🖤 GT"
}

# --- 2. PLAYING 11 ---
playing11 = {
 "Mumbai Indians": ["Rohit Sharma", "Ryan Rickelton", "Suryakumar Yadav", "Tilak Varma", "Hardik Pandya", "Naman Dhir", "Deepak Chahar", "Trent Boult", "Jasprit Bumrah", "Karn Sharma", "Mitchell Santner"],
 "Chennai Super Kings": ["Ruturaj Gaikwad", "Devon Conway", "Shivam Dube", "MS Dhoni", "Ravindra Jadeja", "Rachin Ravindra", "Noor Ahmad", "Matheesha Pathirana", "Khaleel Ahmed", "Anshul Kamboj", "Ayush Mhatre"],
 "Royal Challengers Bengaluru": ["Virat Kohli", "Phil Salt", "Rajat Patidar", "Liam Livingstone", "Krunal Pandya", "Tim David", "Bhuvneshwar Kumar", "Josh Hazlewood", "Yash Dayal", "Suyash Sharma", "Devdutt Padikkal"],
 "Kolkata Knight Riders": ["Quinton de Kock", "Ajinkya Rahane", "Rinku Singh", "Andre Russell", "Ramandeep Singh", "Sunil Narine", "Varun Chakaravarthy", "Harshit Rana", "Vaibhav Arora", "Angkrish Raghuvanshi", "Anrich Nortje"],
 "Sunrisers Hyderabad": ["Travis Head", "Abhishek Sharma", "Ishan Kishan", "Nitish Reddy", "Heinrich Klaasen", "Aniket Verma", "Pat Cummins", "Harshal Patel", "Mohammed Shami", "Zeeshan Ansari", "Eshan Malinga"],
 "Delhi Capitals": ["KL Rahul", "Faf du Plessis", "Abishek Porel", "Axar Patel", "Tristan Stubbs", "Ashutosh Sharma", "Vipraj Nigam", "Mitchell Starc", "Kuldeep Yadav", "Mukesh Kumar", "T Natarajan"],
 "Punjab Kings": ["Priyansh Arya", "Prabhsimran Singh", "Shreyas Iyer", "Nehal Wadhera", "Shashank Singh", "Marcus Stoinis", "Marco Jansen", "Arshdeep Singh", "Yuzvendra Chahal", "Harpreet Brar", "Azmatullah Omarzai"],
 "Rajasthan Royals": ["Yashasvi Jaiswal", "Vaibhav Suryavanshi", "Sanju Samson", "Riyan Parag", "Dhruv Jurel", "Shimron Hetmyer", "Wanindu Hasaranga", "Jofra Archer", "Maheesh Theekshana", "Sandeep Sharma", "Tushar Deshpande"],
 "Lucknow Super Giants": ["Aiden Markram", "Mitchell Marsh", "Nicholas Pooran", "Rishabh Pant", "Ayush Badoni", "David Miller", "Abdul Samad", "Shardul Thakur", "Avesh Khan", "Ravi Bishnoi", "Digvesh Rathi"],
 "Gujarat Titans": ["Shubman Gill", "Sai Sudharsan", "Jos Buttler", "Shahrukh Khan", "Rahul Tewatia", "Rashid Khan", "Washington Sundar", "Mohammed Siraj", "Prasidh Krishna", "Sai Kishore", "Kagiso Rabada"]
}

teams = list(logos.keys())

team1 = st.selectbox("Team 1 (Batting)", teams, index=0)
team2 = st.selectbox("Team 2 (Bowling)", teams, index=1)

st.markdown(f"### {logos[team1]}  VS  {logos[team2]}")

# --- 3. TOSS ---
toss_winner = st.selectbox("Toss Winner", [team1, team2])
toss_decision = st.selectbox("Toss Decision", ["Bat", "Bowl"])

# --- 4. LIVE SCORE INPUT ---
st.markdown("### 📺 Live Score (Manual Update)")
score = st.number_input("Current Score", min_value=0, value=82)
wickets = st.slider("Wickets", 0, 10, 3)
overs = st.number_input("Overs", min_value=0.0, value=10.0, step=0.1)
target = st.number_input("Target", min_value=0, value=160)

# --- 5. PLAYING 11 SHOW ---
with st.expander(f"👥 {team1} Playing 11"):
    for p in playing11.get(team1, []):
        st.write("• " + p)
with st.expander(f"👥 {team2} Playing 11"):
    for p in playing11.get(team2, []):
        st.write("• " + p)

# --- 6. PREDICTION ---
if st.button("🔮 Predict Winner"):
    balls_left = max(1, 120 - int(overs*6))
    crr = score / max(1, overs) if overs>0 else 0
    rrr = (target - score) / (balls_left/6) if balls_left>0 else 0
    win_prob = int(max(10, min(90, 58 + (crr-rrr)*4 - wickets*2 + (5 if toss_winner==team1 else -5))))
    st.markdown(f"### 🏆 {team1 if win_prob>=50 else team2} jinkel - {max(win_prob, 100-win_prob)}% chance")
    st.progress(max(win_prob, 100-win_prob)/100)
    st.write(f"CRR: {crr:.2f} | RRR: {rrr:.2f} | Runs Needed: {target-score} in {balls_left} balls")
    st.balloons()
