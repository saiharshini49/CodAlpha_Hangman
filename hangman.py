import random
import tkinter as tk
from tkinter import messagebox

# Word list
words = ["python", "laptop", "gaming", "hangman", "keyboard"]

# Random word
word = random.choice(words).upper()

guessed = []
wrong = 0

# Hangman stages
stages = [
    """
     -----
     |   |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]

# Window
root = tk.Tk()
root.title("Hangman Game")
root.geometry("400x500")
root.config(bg="#222")

# Labels
title = tk.Label(root, text="HANGMAN", font=("Arial", 22, "bold"),
                 bg="#222", fg="white")
title.pack(pady=10)

hangman_label = tk.Label(root, text=stages[0],
                         font=("Courier", 14),
                         bg="#222", fg="red")
hangman_label.pack()

word_label = tk.Label(root, text="_ " * len(word),
                      font=("Arial", 20),
                      bg="#222", fg="cyan")
word_label.pack(pady=20)

entry = tk.Entry(root, font=("Arial", 18), width=5, justify="center")
entry.pack(pady=10)


def update_word():
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    word_label.config(text=display)
    hangman_label.config(text=stages[wrong])

    # Win
    if all(letter in guessed for letter in word):
        messagebox.showinfo("Hangman", "You Won!")
        root.destroy()

    # Lose
    if wrong == 6:
        messagebox.showerror("Hangman", f"You Lost!\nWord was: {word}")
        root.destroy()


def guess():
    global wrong

    letter = entry.get().upper()
    entry.delete(0, tk.END)

    if len(letter) != 1:
        return

    if letter not in guessed:
        guessed.append(letter)

        if letter not in word:
            wrong += 1

    update_word()


# Button
btn = tk.Button(root, text="Guess",
                font=("Arial", 14),
                bg="green", fg="white",
                command=guess)
btn.pack(pady=10)

# Enter key
root.bind("<Return>", lambda event: guess())

root.mainloop()