import tkinter as tk
import random

class RockPaperScissorsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock, Paper, Scissors")
        self.root.geometry("420x380")
        self.root.resizable(False, False)
        self.root.configure(bg="#2c3e50")

        
        self.player_score = 0
        self.computer_score = 0

        self.title_label = tk.Label(
            root, text="Rock, Paper, Scissors", 
            font=("Helvetica", 20, "bold"), bg="#87bdf3", fg="#ecf0f1"
        )
        self.title_label.pack(pady=15)

        
        self.score_label = tk.Label(
            root, text="Player: 0   |   Computer: 0", 
            font=("Helvetica", 14), bg="#b6acee", fg="#000000"
        )
        self.score_label.pack(pady=5)

        
        self.choices_label = tk.Label(
            root, text="Make your move below!", 
            font=("Helvetica", 12), bg="#91f179", fg="#040607"
        )
        self.choices_label.pack(pady=15)

        
        self.result_label = tk.Label(
            root, text="", 
            font=("Helvetica", 16, "bold"), bg="#f8afe0", fg="#2ecc71"
        )
        self.result_label.pack(pady=10)

        
        button_frame = tk.Frame(root, bg="#f09a9a")
        button_frame.pack(pady=20)

        btn_style = {
            "font": ("Helvetica", 12, "bold"),
            "width": 10,
            "bg": "#f5b8e3",
            "fg": "white",
            "activebackground": "#96e9bb",
            "bd": 0,
            "pady": 8
        }

        tk.Button(button_frame, text="Rock", command=lambda: self.play("Rock"), **btn_style).grid(row=0, column=0, padx=8)
        tk.Button(button_frame, text="Paper", command=lambda: self.play("Paper"), **btn_style).grid(row=0, column=1, padx=8)
        tk.Button(button_frame, text="Scissors", command=lambda: self.play("Scissors"), **btn_style).grid(row=0, column=2, padx=8)

        
        self.reset_btn = tk.Button(
            root, text="Reset Score", command=self.reset_game,
            font=("Helvetica", 10), bg="#dde4a4", fg="white", bd=0, padx=12, pady=5
        )
        self.reset_btn.pack(pady=10)

    def play(self, player_choice):
        choices = ["Rock", "Paper", "Scissors"]
        computer_choice = random.choice(choices)

        self.choices_label.config(text=f"You chose: {player_choice}   |   Computer chose: {computer_choice}")

        if player_choice == computer_choice:
            self.result_label.config(text="It's a Tie!", fg="#18bd94")
        elif (
            (player_choice == "Rock" and computer_choice == "Scissors") or
            (player_choice == "Paper" and computer_choice == "Rock") or
            (player_choice == "Scissors" and computer_choice == "Paper")
        ):
            self.player_score += 1
            self.result_label.config(text="You Win!", fg="#67e69c")
        else:
            self.computer_score += 1
            self.result_label.config(text="Computer Wins!", fg="#e6aee6")

        self.score_label.config(text=f"Player: {self.player_score}   |   Computer: {self.computer_score}")

    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.score_label.config(text="Player: 0   |   Computer: 0")
        self.choices_label.config(text="Make your move below!")
        self.result_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = RockPaperScissorsApp(root)
    root.mainloop()

    