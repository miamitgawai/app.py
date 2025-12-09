import streamlit as st
import random

st.title("🎯 Random Number Guessing Game")

st.write("Welcome to the browser version of your game!")

# --- Difficulty Selection ---
st.subheader("Choose Difficulty Level")
level = st.radio(
    "Select a level:",
    ["Easy (1-10)", "Medium (1-50)", "Hard (1-100)"]
)

if level.startswith("Easy"):
    max_num, attempts = 10, 5
elif level.startswith("Medium"):
    max_num, attempts = 50, 7
else:
    max_num, attempts = 100, 10

st.write(f"**Range:** 1 to {max_num}")
st.write(f"**Attempts Allowed:** {attempts}")

# --- Game State ---
if "secret" not in st.session_state:
    st.session_state.secret = random.randint(1, max_num)
    st.session_state.attempt = 1
    st.session_state.score = 0

# Reset when restarting
if st.button("🔄 Restart Game"):
    st.session_state.secret = random.randint(1, max_num)
    st.session_state.attempt = 1
    st.session_state.score = 0
    st.rerun()

st.subheader(f"Attempt {st.session_state.attempt} / {attempts}")

# --- User Guess Input ---
guess = st.number_input(f"Enter a number (1 to {max_num}):", min_value=1, max_value=max_num, step=1)

if st.button("Submit Guess"):
    if st.session_state.attempt > attempts:
        st.warning("No attempts left! Restart the game.")
    else:
        if guess == st.session_state.secret:
            st.success("🎉 Correct! You guessed the number!")
            st.session_state.score = (attempts - st.session_state.attempt + 1) * 10
            st.balloons()
        elif guess < st.session_state.secret:
            st.info("⬆ Too low! Try again.")
        elif guess > st.session_state.secret:
            st.info("⬇ Too high! Try again.")

        st.session_state.attempt += 1

# --- Score / Result ---
if st.session_state.score > 0:
    st.subheader(f"🏆 Your Score: {st.session_state.score}")

elif st.session_state.attempt > attempts:
    st.error(f"❌ Out of attempts! The number was {st.session_state.secret}")
