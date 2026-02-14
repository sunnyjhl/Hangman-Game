"""Word list for Hangman game and helper to pick a random word.

This module provides a `WORDS` list containing 50 English words suitable
for a Hangman game, and a `get_random_word()` function that returns a
random choice from that list.
"""

import random

WORDS = [
	'apple', 'banana', 'cherry', 'orange', 'grape', 'mango', 'kiwi', 'lemon',
	'peach', 'pear', 'plum', 'strawberry', 'blueberry', 'raspberry', 'pineapple',
	'apricot', 'coconut', 'watermelon', 'cantaloupe', 'papaya', 'avocado', 'tomato',
	'cucumber', 'carrot', 'broccoli', 'spinach', 'lettuce', 'potato', 'onion',
	'garlic', 'mushroom', 'pepper', 'cinnamon', 'sugar', 'honey', 'butter', 'cheese',
	'yogurt', 'cereal', 'biscuit', 'cookie', 'pancake', 'waffle', 'omelette',
	'sandwich', 'burger', 'pizza', 'pasta', 'rice', 'sushi'
]


def get_random_word():
	"""Return a random word from the WORDS list."""
	return random.choice(WORDS)

