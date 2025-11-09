import random

def numberGuessingGames(): 
    print('Select Guessing Difficulty Level:')
    print('1. Easy (1 to 10)')
    print('2. Medium (1 to 50)')
    print('3. Hard (1 to 100)')
    
    try:
        difficultyLevel = int(input("Enter your chosen difficulty level: "))
    except ValueError:
        print("Invalid input! Defaulting to level 1.")
        difficultyLevel = 1

    # Set the range based on difficulty level
    if difficultyLevel == 1:
        highestNumberVal = 10
    elif difficultyLevel == 2:
        highestNumberVal = 50
    elif difficultyLevel == 3:
        highestNumberVal = 100
    else:
        print('Invalid difficulty level entered, defaulting to level 1.')
        highestNumberVal = 10

    print(f'I am guessing a number from 1 to {highestNumberVal}')
    guessAttemptCount = 0  
    correctGuess = random.randint(1, highestNumberVal)
    isCorrect = False

    while not isCorrect:
        try:
            guessAttemptCount += 1
            userGuess = int(input("Enter your guess: "))

            if userGuess < correctGuess:
                print('Your guess number is too low.')
            elif userGuess > correctGuess:
                print('Your guess number is too high.')
            else:
                isCorrect = True
                print(f'🎉 Ah! Congratulations! You guessed it right in {guessAttemptCount} tries.')
        except ValueError:
            print("⚠️ Please enter a valid number!")

# Run the game
numberGuessingGames()
