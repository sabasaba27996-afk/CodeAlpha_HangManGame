import random
import streamlit as st
from hangman import WORDS, MAX_WRONG


def new_game():
    st.session_state.word = random.choice(WORDS)
    st.session_state.guessed = []


st.title("Hangman Game")
if "word" not in st.session_state:
    new_game()

word, guessed = st.session_state.word, st.session_state.guessed
wrong = sum(c not in word for c in guessed)
won = all(c in guessed for c in word)
over = won or wrong >= MAX_WRONG

st.header(" ".join(c if c in guessed else "＿" for c in word))
st.write(f"Chances left: {MAX_WRONG - wrong}")

cols = st.columns(7)
for i, letter in enumerate("abcdefghijklmnopqrstuvwxyz"):
    cols[i % 7].button(letter.upper(), key=letter, disabled=over or letter in guessed,
                       on_click=guessed.append, args=(letter,))

if won:
    st.success(f"You won! The word was '{word}'.")
elif over:
    st.error(f"Game over! The word was '{word}'.")
st.button("New game", on_click=new_game)
