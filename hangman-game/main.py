"""Tkinter Hangman game.

Requirements implemented:
- Tkinter GUI with word display and A-Z letter buttons
- Hangman drawing on a Canvas, 6 wrong guesses allowed
- Win/lose messages, Restart and Quit buttons
- Uses `words.get_random_word()` to pick words
"""

import string
import tkinter as tk
from tkinter import messagebox
from tkinter import font as tkfont

from words import get_random_word


class HangmanApp:
	def __init__(self):
		self.root = tk.Tk()
		self.root.title('Hangman')
		self.root.resizable(False, False)

		self.default_font = tkfont.Font(family='Helvetica', size=14)
		self.word_font = tkfont.Font(family='Helvetica', size=24, weight='bold')

		self.max_wrong = 6
		self.letter_buttons = {}
		self.hangman_parts = []

		self._build_ui()
		self.start_new_game()

	def _build_ui(self):
		main_frame = tk.Frame(self.root, padx=10, pady=10)
		main_frame.pack()

		left_frame = tk.Frame(main_frame)
		left_frame.grid(row=0, column=0, sticky='n')

		right_frame = tk.Frame(main_frame)
		right_frame.grid(row=0, column=1, padx=(12, 0), sticky='n')

		# Canvas for hangman drawing
		self.canvas = tk.Canvas(left_frame, width=280, height=320, bg='white')
		self.canvas.pack()
		self._draw_gallows()

		# Word display
		self.word_var = tk.StringVar(value='')
		self.word_label = tk.Label(right_frame, textvariable=self.word_var, font=self.word_font)
		self.word_label.pack(pady=(0, 8))

		# Guessed letters
		self.guessed_var = tk.StringVar(value='Guessed: ')
		guessed_label = tk.Label(right_frame, textvariable=self.guessed_var, font=self.default_font)
		guessed_label.pack(anchor='w')

		# Letter buttons
		letters_frame = tk.LabelFrame(right_frame, text='Letters', padx=6, pady=6, font=self.default_font)
		letters_frame.pack(pady=(8, 8))

		cols = 9
		row = 0
		col = 0
		for ch in string.ascii_uppercase:
			btn = tk.Button(letters_frame, text=ch, width=3, font=self.default_font,
							command=lambda c=ch: self.on_letter(c))
			btn.grid(row=row, column=col, padx=2, pady=2)
			self.letter_buttons[ch] = btn
			col += 1
			if col >= cols:
				col = 0
				row += 1

		# Controls
		controls = tk.Frame(right_frame)
		controls.pack(pady=(6, 0), fill='x')

		restart_btn = tk.Button(controls, text='Restart', command=self.start_new_game, font=self.default_font)
		restart_btn.pack(side='left', padx=(0, 6))

		quit_btn = tk.Button(controls, text='Quit', command=self.root.destroy, font=self.default_font)
		quit_btn.pack(side='left')

	def _draw_gallows(self):
		c = self.canvas
		# base
		c.create_line(10, 300, 220, 300, width=6, capstyle='round')
		# upright
		c.create_line(60, 300, 60, 30, width=6, capstyle='round')
		# beam
		c.create_line(60, 30, 190, 30, width=6, capstyle='round')
		# rope / noose
		c.create_line(190, 30, 190, 70, width=3)
		# small hook
		c.create_line(182, 30, 198, 30, width=3)

	def _draw_hangman_part(self, step):
		c = self.canvas
		# steps 1..6: head (with face), body, left arm, right arm, left leg, right leg
		if step == 1:
			# head (oval) with simple face
			head = c.create_oval(150, 80, 190, 120, width=3)
			eye_l = c.create_oval(158, 92, 164, 98, fill='black')
			eye_r = c.create_oval(176, 92, 182, 98, fill='black')
			mouth = c.create_arc(158, 100, 182, 114, start=200, extent=140, style='arc', width=2)
			self.hangman_parts.extend([head, eye_l, eye_r, mouth])
		elif step == 2:
			# body (torso)
			body = c.create_line(170, 120, 170, 200, width=3)
			self.hangman_parts.append(body)
		elif step == 3:
			# left arm (with small hand)
			arm_l = c.create_line(170, 140, 140, 170, width=3)
			hand_l = c.create_oval(136, 166, 142, 172, fill='black')
			self.hangman_parts.extend([arm_l, hand_l])
		elif step == 4:
			# right arm (with small hand)
			arm_r = c.create_line(170, 140, 200, 170, width=3)
			hand_r = c.create_oval(196, 166, 202, 172, fill='black')
			self.hangman_parts.extend([arm_r, hand_r])
		elif step == 5:
			# left leg
			leg_l = c.create_line(170, 200, 150, 250, width=3)
			foot_l = c.create_line(144, 250, 156, 250, width=3)
			self.hangman_parts.extend([leg_l, foot_l])
		elif step == 6:
			# right leg
			leg_r = c.create_line(170, 200, 190, 250, width=3)
			foot_r = c.create_line(184, 250, 196, 250, width=3)
			# final detail: cross eyes to indicate defeat
			x1 = c.create_line(156, 94, 162, 100, width=2)
			x2 = c.create_line(162, 94, 156, 100, width=2)
			x3 = c.create_line(174, 94, 180, 100, width=2)
			x4 = c.create_line(180, 94, 174, 100, width=2)
			self.hangman_parts.extend([leg_r, foot_r, x1, x2, x3, x4])

	def start_new_game(self):
		# Reset state
		self.word = get_random_word().lower()
		self.guessed = set()
		self.wrong = 0
		self.hangman_parts = []

		# Clear any dynamic hangman parts
		self.canvas.delete('all')
		self._draw_gallows()

		# Reset buttons
		for btn in self.letter_buttons.values():
			btn.config(state='normal')

		self._update_display()
		self.guessed_var.set('Guessed: ')

	def _update_display(self):
		display = ' '.join([ch.upper() if ch in self.guessed else '_' for ch in self.word])
		self.word_var.set(display)

	def on_letter(self, letter):
		letter_l = letter.lower()
		# Disable the button
		btn = self.letter_buttons.get(letter)
		if btn:
			btn.config(state='disabled')
		# record the guess (correct or wrong)
		self.guessed.add(letter_l)

		if letter_l in self.word:
			self._update_display()
			# check win
			if all(ch in self.guessed or not ch.isalpha() for ch in self.word):
				self._end_game(win=True)
		else:
			self.wrong += 1
			self._draw_hangman_part(self.wrong)

		# Update guessed letters display
		guessed_list = sorted(list(self.guessed))
		self.guessed_var.set('Guessed: ' + ', '.join([g.upper() for g in guessed_list]))

		# check lose
		if self.wrong >= self.max_wrong:
			self._end_game(win=False)

	def _end_game(self, win):
		# Reveal the word
		# reveal the full word in the label
		revealed = ' '.join([ch.upper() if ch.isalpha() else ch for ch in self.word])
		self.word_var.set(revealed)

		if win:
			messagebox.showinfo('Hangman', 'You win! The word was: ' + self.word.upper())
		else:
			messagebox.showinfo('Hangman', 'You lose! The word was: ' + self.word.upper())

		# Disable all letter buttons
		for btn in self.letter_buttons.values():
			btn.config(state='disabled')

	def run(self):
		self.root.mainloop()


if __name__ == '__main__':
	app = HangmanApp()
	app.run()


