# A Simple Calculator


is_running = True
while is_running:
      #Enter the first number
      try:
            first_number = int(input('Pls enter first number: '))
      except ValueError:
            print('Enter a valid number')
            continue

      #Enter the second number
      try:
            second_number = int(input('Pls enter second number: '))
      except ValueError:
            print('Enter a valid number')
            continue

      # functions to execute operations
      def add(first_number, second_number):
             return first_number + second_number

      def subtract(first_number, second_number):
            return first_number - second_number

      def multiply(first_number, second_number):
            return first_number * second_number

      def divide(first_number, second_number):
            if second_number == 0:
                  return print('cannot divide by zero')
            else:
                  return first_number / second_number

      #Choose an operation
      operation_request = input('Pls type an operation(+, -, *, /): ')

      if(operation_request.upper()== '+'):
            result = add(first_number, second_number)
           
      elif (operation_request.upper()== '-'):
            result = subtract(first_number, second_number)
    
      elif (operation_request.upper()== '*'):
            result = multiply(first_number, second_number)
      
      elif (operation_request.upper()== '/'):
            result = divide(first_number, second_number)

      
      else:
            print('Enter a valid operation')
            continue
      print(f'The result is: {result}')
      is_running = False
