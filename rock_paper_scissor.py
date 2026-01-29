import streamlit as st
import random

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Rock Paper Scissors", page_icon="✂️", layout="centered")

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
body {
    background: linear-gradient(to right, #141E30, #243B55);
}
.score-box {
    padding: 15px;
    border-radius: 15px;
    background-color: #0f2027;
    color: white;
    font-size: 20px;
    text-align: center;
}
.big-btn button {
    font-size: 22px !important;
    padding: 15px !important;
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.markdown("<h1 style='text-align:center;color:#00FFD1;'>🪨 Rock Paper Scissors ✂️</h1>", unsafe_allow_html=True)

# ---------- SESSION STATE ----------
if "user_score" not in st.session_state:
    st.session_state.user_score = 0
if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0

# ---------- SCORE ----------
col1, col2 = st.columns(2)
with col1:
    st.markdown(f"<div class='score-box'>👤 You<br><b>{st.session_state.user_score}</b></div>", unsafe_allow_html=True)
with col2:
    st.markdown(f"<div class='score-box'>🤖 Computer<br><b>{st.session_state.computer_score}</b></div>", unsafe_allow_html=True)

st.divider()

# ---------- GAME ----------
choice = st.selectbox("🎯 Choose your move", ["rock", "paper", "scissor"])

st.markdown("<div class='big-btn'>", unsafe_allow_html=True)
play = st.button("▶️ PLAY")
st.markdown("</div>", unsafe_allow_html=True)

if play:
    computer = random.choice(["rock", "paper", "scissor"])

    st.write(f"🧍 You chose: **{choice.upper()}**")
    st.write(f"🤖 Computer chose: **{computer.upper()}**")

    if choice == computer:
        st.info("😐 It's a Tie!")
    elif (
        (choice == "rock" and computer == "scissor") or
        (choice == "paper" and computer == "rock") or
        (choice == "scissor" and computer == "paper")
    ):
        st.success("🎉 YOU WIN!")
        st.balloons()
        st.session_state.user_score += 1
    else:
        st.error("😢 YOU LOSE!")
        st.session_state.computer_score += 1

# ---------- RESET ----------
if st.button("🔄 Reset Game"):
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.success("Game Reset Successfully ✅")
