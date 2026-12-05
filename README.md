# 🐍 Snake Water Gun Game

A fun and interactive **Snake Water Gun Game** developed using Python and Streamlit. Play against the computer, make your moves, track your scores, and see who wins the match!

## 🚀 Live Demo

Add your Streamlit deployment URL here after publishing your application.

## 📸 Project Overview

This web-based game allows users to play Snake Water Gun against a computer opponent through an interactive and user-friendly interface.

The computer randomly selects its choice in every round, and the application automatically determines the winner based on the game rules.

## ✨ Features

- 🎮 Interactive and attractive Streamlit frontend.
- 🐍 Three choices: Snake, Water, and Gun.
- 🤖 Computer opponent with random choices.
- 🏆 Five-round gameplay.
- 📊 Live scoreboard for player and computer.
- 🤝 Automatic draw detection.
- 📋 Round-by-round match history.
- 🎉 Final winner announcement.
- 🔄 Play Again functionality.
- 🎨 Custom CSS styling and responsive layout.

## 📖 Game Rules

The game follows three simple rules:

| Choice | Beats |
|---|---|
| 🐍 Snake | 💧 Water |
| 💧 Water | 🔫 Gun |
| 🔫 Gun | 🐍 Snake |

- If both players select the same option, the round is a draw.
- The player with the highest score after five rounds wins the game.

## 🛠️ Technologies Used

- **Python** – Game logic and programming.
- **Streamlit** – Web application frontend.
- **Random Module** – Generates random computer choices.
- **HTML & CSS** – Custom styling and UI design.
- **Session State** – Maintains scores and game history across interactions.

## 📂 Project Structure

```text
Snake-Water-Gun/
│
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run the project on your local machine.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Snake-Water-Gun
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

```text
http://localhost:8501
```

## 📦 Requirements

The project uses the following Python dependency:

```text
streamlit
```

## 🎯 Learning Outcomes

Through this project, I practised:

- Python conditional statements and loops.
- Functions and dictionaries.
- Random number generation.
- Exception handling.
- Streamlit frontend development.
- Session state management.
- Score tracking and game logic.
- Custom CSS integration with Streamlit.

## 🔮 Future Improvements

- Add difficulty levels.
- Add unlimited gameplay mode.
- Add sound effects and animations.
- Add multiplayer functionality.
- Add a leaderboard system.

## 👨‍💻 Developer

**Ravinder Verma**

MCA – Artificial Intelligence and Machine Learning

- **GitHub:** https://github.com/WinMoneyGaming/
- **LinkedIn:** https://www.linkedin.com/in/ravinder-verma-01854742a/

## ⭐ Support

If you like this project, please give it a ⭐ on GitHub!

---

**Built with ❤️ using Python and Streamlit.**
