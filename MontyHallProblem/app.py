import streamlit as st
import random

st.set_page_config(page_title="Monty Hall Game", layout="centered")

st.title("🚪 Monty Hall Game")
st.caption("Understand probability through play & simulation")

doors = [1, 2, 3]

# -----------------------------
# SESSION STATE INIT
# -----------------------------
def init_game():
    st.session_state.car = random.choice(doors)
    st.session_state.choice = None
    st.session_state.host_open = None
    st.session_state.final_choice = None
    st.session_state.stage = "choose"

if "stage" not in st.session_state:
    init_game()

# Stats
if "wins" not in st.session_state:
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.switch_wins = 0
    st.session_state.stay_wins = 0
    st.session_state.total_games = 0

# -----------------------------
# DASHBOARD
# -----------------------------
st.subheader("📊 Stats Dashboard")

total = st.session_state.total_games
wins = st.session_state.wins
losses = st.session_state.losses

win_rate = (wins / total * 100) if total > 0 else 0
switch_adv = (
    (st.session_state.switch_wins - st.session_state.stay_wins) / total * 100
    if total > 0 else 0
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Games", total)
c2.metric("Wins", wins)
c3.metric("Losses", losses)
c4.metric("Win Rate", f"{win_rate:.1f}%")

st.info(f"🔄 Switching Advantage: {switch_adv:.1f}%")

st.divider()

# -----------------------------
# STAGE 1: CHOOSE
# -----------------------------
if st.session_state.stage == "choose":
    st.subheader("Pick a door")

    cols = st.columns(3)
    for i in range(3):
        with cols[i]:
            st.image("assets/door.png", use_container_width=True)
            if st.button(f"Door {i+1}", key=f"door_{i}"):
                st.session_state.choice = i+1

                remaining = [d for d in doors if d != i+1 and d != st.session_state.car]
                st.session_state.host_open = random.choice(remaining)

                st.session_state.stage = "reveal"
                st.rerun()

# -----------------------------
# STAGE 2: REVEAL
# -----------------------------
elif st.session_state.stage == "reveal":
    st.subheader("Host reveals a goat 🐐")

    cols = st.columns(3)
    for i in range(3):
        door = i + 1
        with cols[i]:
            if door == st.session_state.host_open:
                st.image("assets/goat.png", use_container_width=True)
            else:
                st.image("assets/door.png", use_container_width=True)

    decision = st.radio("Your move:", ["Stay", "Switch"])

    if st.button("Confirm Decision"):
        if decision == "Switch":
            final_choice = [
                d for d in doors
                if d != st.session_state.choice and d != st.session_state.host_open
            ][0]
        else:
            final_choice = st.session_state.choice

        st.session_state.final_choice = final_choice
        st.session_state.decision = decision
        st.session_state.stage = "result"
        st.rerun()

# -----------------------------
# STAGE 3: RESULT
# -----------------------------
elif st.session_state.stage == "result":
    st.subheader("Final Reveal 🎯")

    cols = st.columns(3)
    for i in range(3):
        door = i + 1
        with cols[i]:
            if door == st.session_state.car:
                st.image("assets/car.png", use_container_width=True)
            else:
                st.image("assets/goat.png", use_container_width=True)

    st.write(f"👉 Your final choice: Door {st.session_state.final_choice}")

    won = st.session_state.final_choice == st.session_state.car
    st.session_state.total_games += 1

    if won:
        st.success("🎉 You WON!")
        st.session_state.wins += 1

        if st.session_state.decision == "Switch":
            st.session_state.switch_wins += 1
        else:
            st.session_state.stay_wins += 1
    else:
        st.error("😢 You LOST!")
        st.session_state.losses += 1

    st.write(f"Switch Wins: {st.session_state.switch_wins}")
    st.write(f"Stay Wins: {st.session_state.stay_wins}")

    if st.button("Play Again"):
        init_game()
        st.rerun()

# -----------------------------
# RESET
# -----------------------------
st.divider()
if st.button("Reset Stats"):
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()