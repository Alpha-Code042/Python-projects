#list analyser
is_running =True
num_list = []
while is_running:

      try:
            num_of_digits = int(input('how many number(numbers) would u like to added?: '))
      except:
            print('Please enter a valid number')
      
      is_valid = True
      for i in range(num_of_digits):
            while is_valid:     
                  try:
                        num = float(input('Enter number: '))
                        num_list.append(num)
                        break
                  except:
                        print('please enter a valid number')
                        continue
      is_running = False
      
largest = max(num_list)
smallest = min(num_list)
total = sum(num_list)
print('')
print(f'The largest number is: {largest}')
print(f'The smallest number is: {smallest}')
print(f'The total of all the numbers is: {total}')





