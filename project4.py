#     PYTHON GAME
import random

print(' ')
print(' ')

#Intro Message
game_name = ' PYTHON GAME '
print(game_name.center(80, '='))
print(' ')

restart = True

while True:
      #Getting players input
      play_game = input('Would you like to play the game? ("yes" or "no")?: ')
      play_game_choice = play_game.strip().lower()

      #Validating players decision
      if not (play_game_choice == 'yes' or play_game_choice == 'no'):
            print('Enter valid answer😊')
            continue
      else:
            if play_game_choice =='no':
                  print('let\'s play later✌')
                  break
            else: 
                  while play_game_choice == 'yes':
                        print(' ')
                        
                        #Getting players choice
                        player = input('Choose either "ROCK", "PAPER", or "SCISSOR": ')
                        player_choice = player.strip().lower()

                        #Validating players choice
                        if not (player_choice == 'rock' or player_choice == 'paper' or player_choice == 'scissor'):
                              print('Invalid Response')
                              continue

                        #Getting computers choice
                        computer = ['rock', 'scissor', 'paper']
                        computer_choice = random.choice(computer)
                        print(computer_choice)

                        print(' ')
                        if player_choice == 'rock' and computer_choice == 'scissor':
                              print(f'Player\'s choice: {player_choice}')
                              print(f'Computer\'s choice: {computer_choice}')
                              print('Player Wins 🎉🎉🎉')
                        elif player_choice == 'scissor' and computer_choice == 'paper':
                              print(f'Player\'s choice: {player_choice}')
                              print(f'Computer\'s choice: {computer_choice}')
                              print('Player Wins 🎉🎉🎉')
                        elif player_choice == 'paper' and computer_choice == 'rock':
                              print(f'Player\'s choice: {player_choice}')
                              print(f'Computer\'s choice: {computer_choice}')
                              print('Player Wins 🎉🎉🎉')
                        elif player_choice == computer_choice:
                              print(f'Player\'s choice: {player_choice}')
                              print(f'Computer\'s choice: {computer_choice}')
                              print('It\'s a Tie Game 😲')
                        else:
                              print(f'Player\'s choice: {player_choice}')
                              print(f'Computer\'s choice: {computer_choice}')
                              print('Computer Wins 🎉🎉🎉')

                        print(' ')
                        feedback = input('Do you want to play again?("yes" or "no"): ')
                        user_feedback = feedback.strip().lower()
                        if user_feedback == 'yes':
                              continue
                        elif user_feedback == 'no':
                              print('We can play again later😎')
                              break
                        else: 
                              print('invalid response')
                              restart = False
                              break
                         
      if restart:
            continue