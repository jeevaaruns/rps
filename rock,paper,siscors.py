import tkinter as tk
from tkinter import messagebox
import random

# Function to determine the winner
def play(choice):
    options = ['Rock', 'Paper', 'Scissors']
    computer_choice = random.choice(options)

    # Update computer's choice label
    computer_choice_label.config(text=f"Computer chose: {computer_choice}")

    # Determine the winner
    if choice == computer_choice:
        result = "It's a tie!"
    elif (choice == "Rock" and computer_choice == "Scissors") or \
         (choice == "Paper" and computer_choice == "Rock") or \
         (choice == "Scissors" and computer_choice == "Paper"):
        result = "You win!"
    else:
        result = "Computer wins!"

    # Update result label
    result_label.config(text=result)

# Create the main Tkinter window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("400x400")
root.configure(bg="light blue")

# Heading
heading = tk.Label(root, text="Rock-Paper-Scissors Game", font=("Arial", 16), bg="light blue")
heading.pack(pady=20)

# Instructions
instructions = tk.Label(root, text="Choose Rock, Paper, or Scissors to play!", font=("Arial", 12), bg="light blue")
instructions.pack(pady=10)

# Buttons for user to choose
button_frame = tk.Frame(root, bg="light blue")
button_frame.pack(pady=20)

rock_button = tk.Button(button_frame, text="Rock", font=("Arial", 12), width=10, command=lambda: play("Rock"))
rock_button.grid(row=0, column=0, padx=10)

paper_button = tk.Button(button_frame, text="Paper", font=("Arial", 12), width=10, command=lambda: play("Paper"))
paper_button.grid(row=0, column=1, padx=10)

scissors_button = tk.Button(button_frame, text="Scissors", font=("Arial", 12), width=10, command=lambda: play("Scissors"))
scissors_button.grid(row=0, column=2, padx=10)

# Display computer's choice
computer_choice_label = tk.Label(root, text="Computer chose: ", font=("Arial", 12), bg="light blue")
computer_choice_label.pack(pady=10)

# Display result
result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="light blue")
result_label.pack(pady=20)

# Exit button
exit_button = tk.Button(root, text="Exit", font=("Arial", 12), bg="red", fg="white", command=root.destroy)
exit_button.pack(pady=20)

# Run the app
root.mainloop()