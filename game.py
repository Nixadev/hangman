import random, string

class hangmanGame:
    def __init__ (self, difficulty, library):
        self.word = ""
        self.word_completion = ""
        self.all_letters = list(string.ascii_lowercase)
        self.guessed_letters = []
        self.remainaing_letters = self.all_letters.copy()
        self.difficulty = difficulty
        self.difficulties = list(library.keys())
        self.word_list = library[difficulty]["word_list"]
        self.victory = False
        self.tries = library[difficulty]["tries"]
        self.tries_left = self.tries
        
        def check_victory(self):
            return "_" not in self.word_completion
        
        def choose_word(self):
            self.word = random.choice(self.word_list)
            self.word_completion = "_" * len(self.word)
            
        def ask_letter(self):
            letter = input("Guess a letter: ").lower()
            if len(letter) == 1 and letter in self.all_letters:
                if letter in self.guessed_letters:
                    print("You already guessed that letter. Try again.")
                else:
                    self.guessed_letters.append(letter)
                    self.remainaing_letters.remove(letter)
                    if letter in self.word:
                        print(f"Good guess! {letter} is in the word.")
                        self.update_word_completion(letter)
                    else:
                        self.tries_left -= 1
                        print(f"Sorry, {letter} is not in the word. You have {self.tries_left} tries left.")
            else:
                print("Invalid input. Please enter a single letter.")

        def update_word_completion(self, letter):
            new_completion = list(self.word_completion)
            for idx, char in enumerate(self.word):
                if char == letter:
                    new_completion[idx] = letter
            self.word_completion = "".join(new_completion)
            if self.check_victory():
                self.victory = True
                print(f"Congratulations! You've guessed the word: {self.word}")

        def check_tries_left(self):
            if self.tries_left <= 0:
                print(f"Game over! The word was: {self.word}")
                return False
            return True
        
