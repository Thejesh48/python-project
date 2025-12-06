import random

def get_word():
    a=open('words.txt','r')
    words1=a.read().splitlines()
    return random.choice(words1)

fetch_word=get_word()

name=input("please enter your name")
for i in  fetch_word:
 
  print("*", end = " ")

l=len(fetch_word)
print(f"\nwords has {l} ltters")

def check(fetch_word,your_word,guess1):
   status=''


   for letter in fetch_word:
      if letter in your_word:
         status +=letter
      else:
         status += '*'

      return status
   
def game():
      guess=0
      guessed=False
      your_word=[]
      turns=len(fetch_word)+1
      turns1=turns

      print("total turns:",turns)
      while guess  < turns1:
         guess1 = input("enter your guess: ")
         turns-=1

         print("turns left", turns)

         if guess1 in your_word:
            print("you already guessed")
         elif len(guess1) ==1:
            your_word.append(guess1)
            result=check(fetch_word,your_word,guess1)
            if result== fetch_word:
             guessed=True
             print("you won "+name)
             print("word is"+fetch_word)
            

      else:
       print("invalid entry")
     
      if guess == turns1:
       print("sorry you lost the game")
       print("word is:")
       print(fetch_word)
   
game()