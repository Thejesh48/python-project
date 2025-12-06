import random
 
def get_word():
    a=open('words.txt', 'r')
    words1 =a.read().splitlines()   
    return random.choice(words1)

fetch_word = get_word()
 
name=input("Please Enter Your Name")
for i in fetch_word:

    print("*", end = " ")
     
l = len(fetch_word)                 
print(f"\nWord has {l} letters")
     
def check(fetch_word, your_word, guess1):
    status = ''
     
    for letter in fetch_word:
        if letter in your_word:
            status += letter
        else:
            status += '*'

    return status
def game():
    guess = 0
    guessed = False
    your_word = []
    turns = len(fetch_word) + 1
    turns1 = turns
  
    print("Total turns: ", turns)
    
    while guess < turns1:
        guess1 = input("Enter your guess: ")
        turns -= 1
         
        print("Turns left", turns)
         
        if guess1 in your_word:
            print("You already guessed")
        elif len(guess1) == 1:
             
            your_word.append(guess1)
            result = check(fetch_word, your_word, guess1)
             
            if result == fetch_word:
                guessed = True
                print("You won " + name)
                print("Word is "+ fetch_word)
                turns1=0
            else:
                print(result)
        else:
            print("Invalid entry")
    if guess == turns1:
        print("Sorry You lost the Game")
        print("Word is:")
        print(fetch_word)
 
game()

	
# %d is an old-style string formatting placeholder used in Python to insert an integer (number) into a string.
# 👉 %d means: "Put an integer value here."