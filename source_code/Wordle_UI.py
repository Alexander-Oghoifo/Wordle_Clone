import tkinter as tk
from tkinter import messagebox
import Wordle_game_logic

#Colour Hex Code
background = "#EB6767"
green = "#2EFF3B"
yellow = "#F4FF30"
gray = "#6C6E70"
white = "#FFFFFF"
black = "#000000"
border = "#556655"
empty = "#121213"
kbrd_gray = "#818384"

class App_UI:

    def __init__(self, root):
        self.root = root
        self.root.title("Alexander's Wordle")
        self.root.geometry("600x900")
        self.root.configure(bg=background)

        self.words = Wordle_game_logic.initialisation()

        self.create_header()
        self.create_grid()
        self.create_keyboard()
        self.create_footer()

        self.root.bind("<Key>", self.physical_keyboard)
        self.new_game()

    def create_header(self):
        #Header that appears above the game
        header = tk.Frame(self.root, bg=background)
        header.pack(pady = 15)

        tk.Label(
            header,
            text = "Alex's Wordle",
            font = ("Arial", 28, "bold"),
            fg = white,
            bg = background
        ).pack()

        tk.Label(
            header,
            text = "Guess the word. It's 5 letters long!",
            font = ("Arial", 12),
            fg = black,
            bg = background
        ).pack()

    def create_grid(self):
        self.grid_frame = tk.Frame(self.root, bg = background)
        self.grid_frame.pack(pady = 15)

        self.tiles = []

        for row in range(6):
            tile_row = []

            for col in range(5):
                tile = tk.Label(
                    self.grid_frame,
                    text = "",
                    width = 3,
                    height = 1,
                    font = ("Arial", 24, "bold"),
                    fg = white,
                    bg = empty,
                    relief = "solid",
                    bd = 2,
                    highlightbackground = border
                )

                tile.grid(
                    row = row,
                    column = col,
                    padx = 4,
                    pady = 4,
                    ipadx = 4,
                    ipady = 5
                )

                tile_row.append(tile)

            self.tiles.append(tile_row)

    def create_keyboard(self):
        self.keyboard_frame = tk.Frame(self.root, bg = background)
        self.keyboard_frame.pack(pady = 20)

        keyboard_rows = [
            "QWERTYUIOP",
            "ASDFGHJKL",
            "ZXCVBNM"
        ]

        self.keyboard_buttons = {}

        for row_index, letters in enumerate(keyboard_rows):
            row_frame = tk.Frame(self.keyboard_frame, bg = background)
            row_frame.pack(pady = 4)

            # Enter button
            if row_index == 2:
                tk.Button(
                    row_frame,
                    text = "ENTER",
                    font = ("Arial", 9, "bold"),
                    bg = background,
                    fg = white,
                    command=self.submit_guess
                ).pack(side = "left", padx = 2, ipady = 10)

            for letter in letters:
                button = tk.Button(
                    row_frame,
                    text = letter,
                    font = ("Arial", 11, "bold"),
                    bg = kbrd_gray,
                    fg = white,
                    width = 3,
                    height = 2,
                    relief = "flat",
                    command = lambda l = letter: self.add_letter(l)
                )

                button.pack(side = "left", padx = 2)
                self.keyboard_buttons[letter] = button

            # Backspace
            if row_index == 2:
                tk.Button(
                    row_frame,
                    text = "BS",
                    font = ("Arial", 13, "bold"),
                    bg = kbrd_gray,
                    fg = white,
                    width = 3,
                    height = 2,
                    command = self.delete_letter
                ).pack(side = "left", padx = 2)

    def create_footer(self):
        self.message = tk.Label(
            self.root,
            text = "Good luck!",
            font = ("Arial", 12, "bold"),
            fg = white,
            bg = background
        )
        self.message.pack(pady=5)

        tk.Button(
            self.root,
            text = "NEW GAME",
            font = ("Arial", 10, "bold"),
            bg = green,
            fg = white,
            relief = "flat",
            padx = 15,
            pady = 8,
            command = self.new_game
        ).pack(pady = 10)

        tk.Button(
            self.root,
            text = "QUIT",
            font = ("Arial", 10, "bold"),
            bg = green,
            fg = white,
            relief = "flat",
            padx = 15,
            pady = 20,
            command = self.root.destroy
            ).pack(pady = 10)

    def new_game(self):
        self.answer = Wordle_game_logic.random_word_gen(self.words)
        self.current_row = 0
        self.current_guess = ""
        self.game_over = False

        for row in range(6):
            for col in range(5):
                self.tiles[row][col].config(
                    text = "",
                    bg = background,
                    highlightbackground = border
                    )

        for button in self.keyboard_buttons.values():
            button.config(bg = kbrd_gray)

    def add_letter(self, letter):
        if self.game_over or len(self.current_guess) >= 5:
            return

        self.current_guess += letter.lower()
        self.update_tiles()

    def delete_letter(self):
        if self.game_over:
            return

        self.current_guess = self.current_guess[:-1]
        self.update_tiles()

    def update_tiles(self):
        for col in range(5):
            letter = ""

            if col < len(self.current_guess):
                letter = self.current_guess[col].upper()

            self.tiles[self.current_row][col].config(text=letter)

    def physical_keyboard(self, event):
        if self.game_over:
            return

        if event.keysym == "Return":
            self.submit_guess()
        elif event.keysym == "BackSpace":
            self.delete_letter()
        elif event.char.isalpha() and len(event.char) == 1:
            self.add_letter(event.char.upper())

    def submit_guess(self):
        if self.game_over:
            return

        if len(self.current_guess) != 5:
            self.message.config(
                text="Please enter a 5-letter word!",
                fg = yellow
                )
            return

        guess = self.current_guess.lower()
        valid_word = Wordle_game_logic.check_validity(guess, self.words)
        
        if valid_word == True:
            results = Wordle_game_logic.guess_check(self.answer, guess)
        else:
            self.message.config(
                text="Word not recognised. Please enter a recognised word",
                fg = yellow
                )
            return

        for col in range(5):
            colour = results[col]

            if colour == "green":
                bg_colour = green
            elif colour == "yellow":
                bg_colour = yellow
            else:
                bg_colour = gray

            self.tiles[self.current_row][col].config(
                bg = bg_colour,
                highlightbackground = bg_colour
                )

            letter = guess[col].upper()
            button = self.keyboard_buttons[letter]

            old_colour = button.cget("bg")

            if old_colour != green:
                if colour == "green":
                    button.config(bg = green)
                elif colour == "yellow" and old_colour != green:
                    button.config(bg = yellow)
                elif colour == "gray" and old_colour not in [green, yellow]:
                    button.config(bg = gray)

        if guess == self.answer:
            self.game_over = True
            self.message.config(
                text = "You Win!!!",
                fg = green
                )
            return

        self.current_row += 1
        self.current_guess = ""

        if self.current_row == 6:
            self.game_over = True
            self.message.config(
                text = "Game Over! The answer was: " + self.answer.upper(),
                fg = yellow
                )
            return

        #Consistent message of encouragement
        self.message.config(text = "Keep Going!", fg = white)