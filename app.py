
import streamlit as st
import random

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Snake Water Gun | Game",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0f172a, #172554, #312e81);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #facc15;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    font-size: 17px;
    color: #cbd5e1;
    margin-bottom: 30px;
}

.choice-card {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.15);
    padding: 20px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 10px;
}

.choice-emoji {
    font-size: 55px;
}

.choice-name {
    font-size: 23px;
    font-weight: bold;
    color: #f8fafc;
}

.score-card {
    background: rgba(255,255,255,0.10);
    padding: 22px;
    border-radius: 16px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.15);
}

.score-number {
    font-size: 35px;
    font-weight: bold;
    color: #facc15;
}

.score-label {
    font-size: 16px;
    color: #cbd5e1;
}

.result-card {
    background: rgba(255,255,255,0.09);
    border-radius: 15px;
    padding: 20px;
    text-align: center;
    margin-top: 20px;
}

div.stButton > button {
    width: 100%;
    border-radius: 12px;
    height: 55px;
    font-size: 18px;
    font-weight: bold;
    background: #facc15;
    color: #111827;
    border: none;
    transition: 0.3s;
}

div.stButton > button:hover {
    background: #fde047;
    color: #111827;
    border: none;
    transform: scale(1.02);
}

</style>
""", unsafe_allow_html=True)


# ---------------- GAME DATA ----------------

choices = {
    "Snake": {"emoji": "🐍", "number": 0},
    "Water": {"emoji": "💧", "number": 1},
    "Gun": {"emoji": "🔫", "number": 2}
}

# Winning combinations:
# Snake beats Water
# Water beats Gun
# Gun beats Snake


# ---------------- SESSION STATE ----------------

if "user_score" not in st.session_state:
    st.session_state.user_score = 0

if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0

if "draws" not in st.session_state:
    st.session_state.draws = 0

if "round_number" not in st.session_state:
    st.session_state.round_number = 1

if "history" not in st.session_state:
    st.session_state.history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "game_over" not in st.session_state:
    st.session_state.game_over = False


# ---------------- GAME FUNCTIONS ----------------

def reset_game():
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.session_state.draws = 0
    st.session_state.round_number = 1
    st.session_state.history = []
    st.session_state.last_result = None
    st.session_state.game_over = False


def play_game(user_choice):

    if st.session_state.game_over:
        return

    computer_choice = random.choice(list(choices.keys()))

    # Decide winner
    if user_choice == computer_choice:
        result = "Draw"
        st.session_state.draws += 1

    elif (
        (user_choice == "Snake" and computer_choice == "Water") or
        (user_choice == "Water" and computer_choice == "Gun") or
        (user_choice == "Gun" and computer_choice == "Snake")
    ):
        result = "You Won"
        st.session_state.user_score += 1

    else:
        result = "Computer Won"
        st.session_state.computer_score += 1

    # Store round details
    round_data = {
        "Round": st.session_state.round_number,
        "Your Choice": user_choice,
        "Computer Choice": computer_choice,
        "Result": result
    }

    st.session_state.history.append(round_data)
    st.session_state.last_result = round_data

    st.session_state.round_number += 1

    if st.session_state.round_number > 5:
        st.session_state.game_over = True


# ---------------- FRONTEND ----------------

st.markdown(
    '<div class="main-title">🐍 SNAKE WATER GUN 💧</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Challenge the computer and become the champion!</div>',
    unsafe_allow_html=True
)

# Game instructions
with st.expander("📖 How to Play"):
    st.markdown("""
    - 🐍 **Snake beats Water**
    - 💧 **Water beats Gun**
    - 🔫 **Gun beats Snake**
    - Same choices result in a Draw.
    - The game has 5 rounds.
    """)

st.divider()

# ---------------- SCOREBOARD ----------------

st.markdown("### 🏆 LIVE SCOREBOARD")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="score-card">
        <div class="score-label">👤 YOUR SCORE</div>
        <div class="score-number">{st.session_state.user_score}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="score-card">
        <div class="score-label">🤖 COMPUTER</div>
        <div class="score-number">{st.session_state.computer_score}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="score-card">
        <div class="score-label">🤝 DRAWS</div>
        <div class="score-number">{st.session_state.draws}</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# ---------------- ROUND INFORMATION ----------------

if not st.session_state.game_over:
    st.info(
        f"🎮 Round {st.session_state.round_number} of 5"
    )
else:
    st.success("🏁 Game Completed! Check your final result below.")

# ---------------- CHOICE SECTION ----------------

st.markdown("### 🎯 Make Your Move")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="choice-card">
        <div class="choice-emoji">🐍</div>
        <div class="choice-name">SNAKE</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Choose Snake", key="snake", disabled=st.session_state.game_over):
        play_game("Snake")
        st.rerun()

with col2:
    st.markdown("""
    <div class="choice-card">
        <div class="choice-emoji">💧</div>
        <div class="choice-name">WATER</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Choose Water", key="water", disabled=st.session_state.game_over):
        play_game("Water")
        st.rerun()

with col3:
    st.markdown("""
    <div class="choice-card">
        <div class="choice-emoji">🔫</div>
        <div class="choice-name">GUN</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Choose Gun", key="gun", disabled=st.session_state.game_over):
        play_game("Gun")
        st.rerun()


# ---------------- LAST ROUND RESULT ----------------

if st.session_state.last_result:

    last = st.session_state.last_result

    st.markdown("### 🎲 Last Round Result")

    st.markdown(f"""
    <div class="result-card">
        <h3>Round {last['Round']}</h3>
        <h2>
            {choices[last['Your Choice']]['emoji']}
            {last['Your Choice']}
            &nbsp; VS &nbsp;
            {choices[last['Computer Choice']]['emoji']}
            {last['Computer Choice']}
        </h2>
        <h2 style="color:#facc15;">{last['Result']}</h2>
    </div>
    """, unsafe_allow_html=True)

    if last["Result"] == "You Won":
        st.success("🎉 Great move! You won this round.")
    elif last["Result"] == "Computer Won":
        st.error("😔 Computer won this round. Try again!")
    else:
        st.info("🤝 Both selected the same choice. It's a draw!")


# ---------------- GAME HISTORY ----------------

if st.session_state.history:

    st.markdown("### 📋 MATCH HISTORY")

    st.dataframe(
        st.session_state.history,
        use_container_width=True,
        hide_index=True
    )


# ---------------- FINAL RESULT ----------------

if st.session_state.game_over:

    st.divider()
    st.markdown("## 🏆 FINAL GAME RESULT")

    if st.session_state.user_score > st.session_state.computer_score:
        st.balloons()
        st.success("🎉 CONGRATULATIONS! YOU WON THE GAME!")

    elif st.session_state.user_score < st.session_state.computer_score:
        st.error("🤖 COMPUTER WON THE GAME! BETTER LUCK NEXT TIME.")

    else:
        st.info("🤝 THE GAME IS A DRAW!")

    st.markdown(
        f"""
        **Your Score:** {st.session_state.user_score}

        **Computer Score:** {st.session_state.computer_score}

        **Total Draws:** {st.session_state.draws}
        """
    )

    if st.button("🔄 PLAY AGAIN", key="play_again"):
        reset_game()
        st.rerun()


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#cbd5e1;">
        <p>🐍 Snake Water Gun Game | Built with Python & Streamlit</p>
        <p>Have fun playing! 🚀</p>
    </div>
    """,
    unsafe_allow_html=True
)
