import tkinter as tk
from tkinter import messagebox
import random

# Define upper and lower bounds for the game
lower_limit = 1
upper_limit = 10

# Game settings
max_attempts = 5  # NEW: limit attempts


def new_game():
    """Start (or restart) a new round."""
    global secret_number, attempts_left
    secret_number = random.randint(lower_limit, upper_limit)
    attempts_left = max_attempts

    # Reset UI state
    guess_entry.delete(0, tk.END)
    result_label.config(text="")
    attempts_label.config(text=f"Attempts left: {attempts_left}")
    guess_entry.config(state="normal")
    guess_button.config(state="normal")
    guess_entry.focus_set()


# Function to check if the user's guess is correct
def check_guess():
    global attempts_left

    raw = guess_entry.get().strip()

    # NEW: input validation
    if not raw:
        messagebox.showwarning("Invalid input", "Please enter a number.")
        return

    try:
        user_guess = int(raw)
    except ValueError:
        messagebox.showwarning("Invalid input", "Please enter a valid integer.")
        return

    # NEW: range validation
    if not (lower_limit <= user_guess <= upper_limit):
        messagebox.showwarning(
            "Out of range",
            f"Please enter a number between {lower_limit} and {upper_limit}.",
        )
        return

    # Consume an attempt for a valid guess
    attempts_left -= 1
    attempts_label.config(text=f"Attempts left: {attempts_left}")

    if user_guess == secret_number:
        result_label.config(text="Correct!")
        messagebox.showinfo("Congratulations", "Congratulations! You guessed it!")
        # NEW: lock UI after win
        guess_entry.config(state="disabled")
        guess_button.config(state="disabled")
        return

    if attempts_left == 0:
        result_label.config(text=f"Game over! The number was {secret_number}.")
        # NEW: lock UI after lose
        guess_entry.config(state="disabled")
        guess_button.config(state="disabled")
        return

    # Give hint
    if user_guess < secret_number:
        result_label.config(text="Try a higher number.")
    else:
        result_label.config(text="Try a lower number.")


# Function to exit the application
def exit_game():
    root.destroy()  # Close the Tkinter window and exit the application


# Create the main application window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("420x240")

# Change the background color of the window and label to salmon
root.configure(bg="pink1")

# Create and place widgets using grid
instructions_label = tk.Label(
    root, text=f"Guess a number between {lower_limit} and {upper_limit}:", bg="pink1"
)
instructions_label.grid(row=0, column=0, columnspan=3, padx=10, pady=(10, 0))

# NEW: attempts label
attempts_label = tk.Label(root, text="", bg="pink1")
attempts_label.grid(row=1, column=0, columnspan=3, padx=10, pady=(5, 0))

guess_entry = tk.Entry(root)
guess_entry.grid(row=2, column=0, columnspan=3, padx=10, pady=(5, 0))

guess_button = tk.Button(root, text="Guess", command=check_guess)
guess_button.grid(row=3, column=0, padx=10, pady=10, sticky="ew")

# NEW: New Game button
new_game_button = tk.Button(root, text="New Game", command=new_game)
new_game_button.grid(row=3, column=1, padx=10, pady=10, sticky="ew")

exit_button = tk.Button(root, text="Exit", command=exit_game)
exit_button.grid(row=3, column=2, padx=10, pady=10, sticky="ew")

result_label = tk.Label(root, text="", bg="pink1")
result_label.grid(row=4, column=0, columnspan=3, padx=10, pady=(0, 10))

# Center-align the widgets
for r in range(5):
    root.grid_rowconfigure(r, weight=1)
for c in range(3):
    root.grid_columnconfigure(c, weight=1)

# NEW: initialize game state
new_game()

# Run the main loop
root.mainloop()
