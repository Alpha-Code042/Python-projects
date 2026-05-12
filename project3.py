#list analyser

while True:
      user_input = input('pls enter five numbers: ')

      num = user_input.split()
      numbers = []
      for n in num:
            if not (n.lstrip('-').isdigit()):
                  print('Enter a valid number')
                  continue
            numbers.append(int(n))

      largest = max(numbers)
      smallest = min(numbers)
      total = sum(numbers)

    
      print(f'The largest number is: {largest}')
      print(f'The smallest number is: {smallest}')
      print(f'The total of all the numbers is: {total}')
      
