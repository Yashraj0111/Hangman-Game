import random

def hangman():
    
    words = ["apple", "banana", "grape", "orange", "peach"]
    
   
    word = random.choice(words)
    
   
    guessed = ["_"] * len(word)  # display underscores for each letter
    attempts = 6  # max wrong guesses
    guessed_letters = []  # to keep track of already guessed letters

    print("Welcome to Hangman!")
    print("Word to guess: ", " ".join(guessed))
    
   
    while attempts > 0 and "_" in guessed:
        guess = input("Guess a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.")
            continue
        
        if guess in guessed_letters:
            print("You already guessed that letter. Try again.")
            continue
        
        guessed_letters.append(guess)
        
        if guess in word:
           
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
            print("Correct! ", " ".join(guessed))
        else:
            attempts -= 1
            print(f"Wrong! You have {attempts} attempts left.")
        
        print("Guessed letters: ", " ".join(guessed_letters))
    
   
    if "_" not in guessed:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("😢 Game over! The word was:", word)
hangman()
