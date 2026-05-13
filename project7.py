#NUMBER GUESSING GAME

import random

lowest_num = 1
highest_num = 100

#generate a random number within a specific range
answer = random.randint(lowest_num, highest_num)
guesses = 0
is_playing = True

while is_playing:
      #get and validate user input
      try:
            user_guess = int(input(f'Enter a number between {lowest_num} and {highest_num}: '))

            if user_guess < lowest_num or user_guess > highest_num:
                  print('Number out of range')
                  print(f'Please select a number between {lowest_num} and {highest_num}') 

            #checks if the user guess is lower than the genarated answer
            elif user_guess < answer:
                  print('Too low, Try again!')
                  guesses += 1

            #checks if the user guess is higher than the genarated answer          
            elif user_guess > answer:
                  print('Too high, Try again!')
                  guesses +=1
            
            #Displays a congratulatory message for the user
            else:
                  print('CORRECT🎉🎉🎉🎉')
                  print(f'The correct answer is {answer}')
                  print(f'Number of guesses: {guesses}')
                  is_playing = False
      except ValueError:
            print('invalid answer')
            print(f'Please select a number between {lowest_num} and {highest_num}') 