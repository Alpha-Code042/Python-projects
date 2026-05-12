# A Simple Calculator

while True:
      #Enter the first number
      first_number = input('Pls enter first number: ')
      if not (first_number.lstrip('-').isdigit()):
            print('Enter a valid number')
            continue
      first_number = int(first_number)

      #Enter a second number
      second_number = input('Pls enter Second number: ')
      if not (second_number.lstrip('-').isdigit()):
            print('Enter a valid number')
            continue
      second_number = int(second_number)

      #Choose an operation
      operation_request = input('Pls type an operation(+, -, *, /): ')

      if(operation_request.upper()== '+'):
            result = first_number + second_number
           
      elif (operation_request.upper()== '-'):
            result = first_number - second_number
         
      elif (operation_request.upper()== '*'):
            result = first_number * second_number
            
      elif (operation_request.upper()== '/'):
            if(second_number == 0):
                  print('cannot divide by zero')
                  continue
            result = first_number / second_number
            print(f'The result is: {result}')
      
      else:
            print('Enter a valid operation')
            continue
      print(f'The result is: {result}')
      break
