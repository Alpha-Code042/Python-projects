# Even or Odd Checker

while True:
      number = input('Pls enter a number or enter Q to quit: ')
      #exists the game is the condition is true
      if (number.upper() == 'Q'):
            print('You exited the game')
            break
      #checks if the input is a number 
      if not (number.lstrip('-').isdigit()):
            print('Enter a valid number')
            continue
      #converts the number to an integer
      number = int(number)
      if (number % 2 == 1):
            print(f'{number} is an Odd number')
      else:
            print(f'{number} is an Even number')
            

