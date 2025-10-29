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


# Wörterlisten für unterschiedliche Level
levelOne = ["Python", "Java", "Linux", "Microsoft", "Apple", "Duke", "Tux", "Snake", "Post", "Campus"]
levelTwo = ["Algorithm", "Programming", "Encryption", "Inheritance", "Encapsulation", "Comprehension", "Metabolism", "Abstraction", "Interface", "Application"]
levelThree = ["Polymorphism", "Synchronization", "Multithreading", "Mitochondrion", "Polypeptide", "Desoxyribonucleinacid", "Photosynthesis", "Phosphorylation", "Carbonhydrate", "Bioluminiscence", "Electrophoresis", "Immunoglobulin"]

# Globale Variablen
word = ""
progress = []
fail = []
currentLevel = 1
win = False
player = ""
maxTime = 20
roundsToAdvance = 3   # Anzahl erfolgreicher Runden in Folge für Levelaufstieg


def setWord(level):
    if level == 1:
        return random.choice(levelOne).lower()
    elif level == 2:
        return random.choice(levelTwo).lower()
    else:
        return random.choice(levelThree).lower()


def gameDisplay():
    print(hangMan[len(fail)])
    print("WORD: " + ' '.join(progress) + "\n")
    print("WRONG GUESSES:" + ', '.join(fail) + "\n")


def takeGuess():
    while True:
        g = input("ENTER YOUR NEXT GUESS (SINGLE LETTER): \n").lower()
        if g.isalpha() and len(g) == 1:
            break
        else:
            print("INVALID INPUT. ENTER A SINGLE LETTER.\n")

    if g in word and g not in progress:
        for i in range(len(word)):
            if word[i] == g:
                progress[i] = g
        
    elif g in word and g in progress:
        print("YOU ALREADY GUESSED THIS ONE. CHOOSE ANOTHER LETTER!\n")
    else:
        if g.upper() not in fail:
            fail.append(g.upper())
       


def setUp(level):
    global fail, progress, word
    word = setWord(level)
    progress = ['_'] * len(word)
    fail = []


def game(level):
    global win
    setUp(level)

    startTime = time.time()
    playTime = 0

    while len(fail) < len(hangMan) - 1 and '_' in progress and playTime < maxTime:
        gameDisplay()
        takeGuess()
        playTime = time.time() - startTime

    if '_' not in progress:
        print("CORRECT! THE WORD WAS: " + word + "\n")
        win = True
    elif playTime >= maxTime:
        print(f"TIME’S UP! YOU HAD {maxTime} SECONDS. THE WORD WAS: {word}\n")
        win = False
    else:
        print("GAME OVER! THE WORD WAS: " + word + "\n")
        win = False


def play():
    global win, currentLevel, player, maxTime, roundsToAdvance

    print(logo)
    name = input("HELLO, YOU! ENTER YOUR NAME: \n")
    t = 0
    r = 0

    while t == 0:
        try:
            maxTime = int(input("SET MAXIMUM TIME PER ROUND (IN SECONDS): "))
            t = 1
            
        except ValueError:
            print("TRY AGAIN")

            
    while r == 0:
        try:
            roundsToAdvance = int(input("SET NUMBER OF CONSECUTIVE WINS REQUIRED TO ADVANCE LEVEL: "))
            r = 1
        except ValueError:
            print("TRY AGAIN")
            
            
        

    start = input(f"ARE YOU GAME, {name}? [y/n]\n").lower()
    if start != "y":
        print(f"BYE BYE {name}!")
        return

    consecutiveWins = 0
    roundCounter = 1

    while True:
        print(f"\nLEVEL {currentLevel}, ROUND {roundCounter}\n")
        game(currentLevel)

        if win:
            consecutiveWins += 1
            print(f"WIN STREAK: {consecutiveWins}/{roundsToAdvance} consecutive wins needed!\n")

            if consecutiveWins >= roundsToAdvance:
                if currentLevel < 3:
                    currentLevel += 1
                    consecutiveWins = 0
                    print(f"YOU ADVANCED TO LEVEL {currentLevel}!\n")
                else:
                    print("YOU COMPLETED ALL LEVELS! NOW GET BACK TO WORK!\n")
                    break
        else:
            print("YOU LOST! WIN STREAK RESET TO 0.\n")
            consecutiveWins = 0

        again = input(f"ARE YOU STILL GAME, {name}? [y/n]\n").lower()
        if again == "n":
            print(f"BYE BYE {name}!")
            break
        elif again != "y":
            print(f"CAN'T YOU READ, {name}? ENTER 'y' or 'n'.\n")

        roundCounter += 1


# Start the game
play()
