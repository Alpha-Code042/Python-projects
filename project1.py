# Even or Odd Checker

while True:
      number = input('Pls enter a number or enter Q to quit: ')

      if (number.upper() == 'Q'):
            print('You exited the game')
            break

      if not (number.lstrip('-').isdigit()):
            print('Enter a valid number')
            continue

      number = int(number)
      if (number % 2 == 1):
            print(f'{number} is an Odd number')
      else:
            print(f'{number} is an Even number')
            

