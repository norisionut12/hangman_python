# Hangman in Python

Buta Noris Ionuț

A Hangman game with a graphical interface, made with `pygame`. You guess a random word by clicking letters before the man is fully drawn. The interface and the words are in Romanian.

![Gameplay](screenshot.png)

## How to run

```bash
pip install pygame
python main.py
```

## How to play

- Click a letter to guess it: correct letters turn **green**, wrong letters turn **red** and add one part to the man.
- **7 wrong letters** and you lose; guess the whole word first and you win.
- **Score:** +20 for a correct letter, −10 for a wrong one, +100 for guessing the word.
- **H:** hint, reveals one hidden letter for −40 points.
- **R:** restart with a new word.

The project report (in Romanian) is in [Proiect Python.docx](Proiect%20Python.docx).
