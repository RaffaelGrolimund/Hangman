import random
import time


hangMan = ['''

  +---+
  |   |
      |
      |
      |
      |
=========''', '''

  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''

  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''

  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''

  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''

  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''

  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']

logo = '''
 __        __   _                            _                         
 \ \      / /__| | ___ ___  _ __ ___   ___  | |_ ___   
  \ \ /\ / / _ \ |/ __/ _ \| '_ ' _ \ / _ \ | __/ _ \   
   \      /  __/ | |_| |_| | | | | | |  __/ | || |_| |     
    \_/\_/ \___|_|\___\___/|_| |_| |_|\___|  \__\___/       
                                                                              
      _   _                                                   
     | | | | __ _ _ __   __ _ _ __ ___   __ _ _ __            
     | |_| |/ _' | '_ \ / _' | '_ ' _ \ / _' | '_ \           
     |  _  | |_| | | | | |_| | | | | | | |_| | | | |          
     |_| |_|\__'_|_| |_|\__' |_| |_| |_|\__'_|_| |_|
                         |___/ 

                         +---+
                         |   |
                         O   |
                        /|\  |
                        / \  |
                             |
   ===================================================      
                                                          
'''


# List of words for each level
levelOne = ["Python", "Java", "Linux", "Microsoft", "Apple", "Duke", "Tux", "Snake", "Post", "Campus"]

levelTwo = ["Algorithm", "Programming", "Encryption", "Inheritance", "Encapsulation", "Comprehension", "Metabolism", "Abstraction", "Interface", "Application"]

levelThree = ["Polymorphism", "Synchronization", "Multithreading", "Mitochondrion", "Polypeptide", "Desoxyribonucleinacid", "Photosynthesis", "Phosphorylation", "Carbonhydrate", "Bioluminiscence", "Electrophoresis", "immunoglobulin"]


# global variables
word = ""
progress = []
fail = []
currentLevel = 1
win = False
player = ""


def setWord(level):
    
    if level == 1:
        return random.choice(levelOne).lower()
    elif level == 2:
        return random.choice(levelTwo).lower()
    else:
        return random.choice(levelThree).lower()


# Helper functions

def gameDisplay():
    
    print(hangMan[len(fail)])
    print("WORD: " + ' '.join(progress)+"\n")
    print("WRONG GUESSES:" + ', '.join(fail)+"\n")


def takeGuess():
    
    while True:
        g = input("ENTER YOU NEXT GUESS (SINGLE LETTER): \n").lower()
        if g.isalpha() and len(g) == 1:
            break
        else:
            print("INVALID INPUT. ENTER A SINGLE LETTER. IT'S NOT THAT HARD: \n")

    if g in word and g not in progress:
      
        for i in range(len(word)):
            if word[i] == g:
                progress[i] = g
        print("LOOK AT THIS LUCKY GUESSER!\n")
    elif g in word and g in progress:
        print("YOU ALREADY GUESSED THIS ONE. CHOOSE ANOTHER LETTER!\n")
    else:
        if g.upper() not in fail:
            fail.append(g.upper())
        print("WRONG! ARE YOU EVEN TRYING?\n")


def setUp(level):
    
    global fail, progress, word
    
    word = setWord(level)
    progress = ['_'] * len(word)
    fail = []
    
# Game

def game(level):

    global win

    maxTime = 20 ######################################################################### default Time in seconds, Änderung: User soll maxTime setzen können. 

    setUp(level)

    startTime = time.time()

    playTime = 0

  
    
    while len(fail) < len(hangMan) - 1 and '_' in progress and playTime < maxTime:
            gameDisplay() 
            takeGuess()
            playTime = time.time() - startTime
            
       
       
    
    if '_' not in progress:
        print("CORRECT! THE WORD WAS: " + word +"\n")
        win = True
    else:
        print("GAME OVER! THE WORD WAS: " + word+"\n")
        win = False


# Game Loop

def play():

    global win
    global currentLevel
    global player
    global count
    
    count = 0
    a = 0
    round = 1

    

    
    print(logo)

    name = input("HELLO, YOU! ENTER YOUR NAME: \n")

    start = input(f"ARE YOU GAME, {name}? [y/n]\n")

    
    if(start == "n"):
        print(f"BYE BYE {name}!")
    elif(start != "y"):
        print(f"CAN'T YOU READ, {name}? ENTER 'y' or 'n'.\n")
    else:
        while True:

            if (count !=0):
                a = input(f"ARE YOU STILL GAME, {name}? [y/n]\n")
        
            if (a == "y" or count == 0):
                print(f"LEVEL {currentLevel}, ROUND {round}\n")
                game(currentLevel)
                if win == True:
                    if currentLevel < 3 and round == 4: ####################################################### Anzahl der Runden auch über User-Eingabe, Schwierigkeitsgrad
                        currentLevel += 1
                        print(f"YOU ADVANCED TO LEVEL {currentLevel}!\n")
                        round = 1
                    elif currentLevel < 3 and round < 4:
                        print("YOU WON THE ROUND. NOW, DON'T GET COCKY!\n")
                        round += 1
                    else:
                        print("YOU COMPLETED THE GAME. NOW, GO BACK TO WORK!\n")
                else:
                    print(f"THIS GAME MIGHT NOT BE TOO HARD FOR YOU. TRY AGAIN ON LEVEL {currentLevel}\n")
                count += 1
   
            elif(a == "n"):
                print(f"BYE BYE {name}!")
                break
            else:
                print(f"CAN'T YOU READ, {name}? ENTER 'y' or 'n'.\n")
                count += 1

   
        

# Starting the game
play()
