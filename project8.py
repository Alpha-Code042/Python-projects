#Banking System

#Function to create an account
def create_acct():
      creating = True
      while creating:
            print('')
            user_name = input('Enter username: ').strip().lower()
            if user_name =='':
                  print('Username can not be empty')
                  continue
            elif user_name  in users.keys():
                  print('User already exists')

                  #ask if user wants to update the password
                  while user_name:
                        print('')
                        update = input('Would you like to update the password? (Enter yes or no): ').strip().lower()
                        if update == 'no':
                              break
                        elif update == 'yes':
                              while user_name:
                                    password = input('Enter your password: ').strip()
                                    if password == '':
                                          print('Password can not be empty')
                                          continue
                                    else:
                                          print('')
                                          print('Password updated successfully')
                                          break
                        break
            else:
                  while user_name:
                        password = input('Enter your password: ').strip()
                        if password == '':
                              print('Password can not be empty')
                              continue
                        else:
                              users[user_name] = {'password' : password, 'balance' : 0}
                              print('')
                              print('Bank account created successfully')
                              break
            
            creating = False
      
#Function to log in
def log_in():
      #checks if there is an existing account
      if users == {}:
            print('')
            print('You cannot log in at the moment')
            print('Please register an acct first')
            return None
            
      while True:
            print('')
            user_log_name = input('Enter your username: ').strip().lower()
            if user_log_name == '':
                  print('')
                  print('Username cannot be empty')
                  continue
            while user_log_name:
                  print('')
                  user_log_password = input('Enter your password: ')
                  if user_log_password =='':
                        print('')
                        print('Password cannot be empty')
                        continue
                  else:
                        break
            
            #checks if the user_log_name already exists in users acccounts dictionary
            if user_log_name not in users:
                  print('')
                  print('Your username is wrong')
                  continue
            elif users[user_log_name]['password'] != user_log_password:
                  print('')
                  print('Your password is wrong')
                  continue
            else:
                  print('')
                  print('Log in successful')
                  print(f'welcome {user_log_name}')
                  break
      return user_log_name

#Function for bank interface
def bank_interface(current_user):
      while True:

            while True:
                  print('')
                  print('1. Deposit money')
                  print('2. Withdraw money')
                  print('3. Check balance')
                  print('4. Log out')
                  try:
                        print('')
                        second_choice = int(input('What do u want to do?: '))
                        if second_choice not in [1,2,3,4]:
                              print('')
                              print('choice out of range')
                              print('')
                              print('Enter 1 to Deposit money \nEnter 2 to Withdraw money \nEnter 3 to check balance \nEnter 4 to log out')
                              continue
                        elif second_choice == 1:
                              deposit(current_user)
                        elif second_choice == 2:
                              withdraw(current_user)
                        elif second_choice == 3:
                              balance(current_user)
                        else:
                              print('')
                              print('Log out successful')
                              break

                  except ValueError:
                        print('')
                        print('invalid input')
                        print('')
                        print('Enter 1 to Deposit money \nEnter 2 to Withdraw money \nEnter 3 to check balance \nEnter 4 to log out')
                        continue

            break

def deposit(current_user):
      while True:
            try:
                  print('')
                  amount = float(input('Enter amount to be deposited: '))

                  #checks if the amount is greater or equal to zero
                  if amount <= 0:
                        print('')
                        print('Amount to be deposited should be greater than zero')
                  else:
                        users[current_user]['balance'] += amount
                        print('')
                        print(f' You deposited ${amount} successfully')
                        break
            except ValueError:
                  print('')
                  print('Please enter a valid amount')
                  continue

def withdraw(current_user):
      #checks if users has any money in he's or her account
      if users[current_user]['balance'] == 0:
            print('')
            print('You don\'t have any money in your account yet')
      else:
            while True:
                  try:
                        print('')
                        amount = float(input('Enter amount to be withdrawn: '))
                        if amount <= 0:
                              print('')
                              print('Amount to be withdrawn should be greater than zero')
                              continue

                        #checks for insufficient balance
                        elif amount > users[current_user]['balance']:
                              print('')
                              print('Insufficient Balance')
                              continue
                        else:
                              users[current_user]['balance'] -= amount
                              print('')
                              print(f' You withdrew ${amount} successfully')
                              break
                  except ValueError:
                        print('')
                        print('Please enter a valid amount')
                        continue



def balance(current_user):
      #Displays the users balance
      print('')
      print('Acount Details'.center(30, '*'))
      print('')
      print(f'User:--------------> {current_user}')
      print(f'Balance:-----------> ${users[current_user]['balance']}')




#create a dictionary to store users, user password and balance
users = {}

active = True
while active:
      while True:
            print('')
            print('AlphaCode Bank App'.center(60, '='))
            print('')
            print('Welcome to AlphaCode Bank')
            print('')
            #Print Bank menu
            print('1. Create Bank Account')
            print('2. Log in to your account')
            print('3. Close Bank App')
            print('')
      
            try:
                  print('')
                  user_choice = int(input('What would you like to do: '))

                  #validate user's choice
                  if user_choice not in [1,2,3]:
                        print('')
                        print('Enter 1 to create an account \nEnter 2 to Log in existing account \nEnter 3 to close the bank app')
                  elif user_choice == 1:
                        create_acct()
                  elif user_choice == 2:
                        current_user = log_in()
                        if current_user:
                              bank_interface(current_user)
                  else:
                        print('')
                        print('You existed the app')
                        break
      
            except ValueError:
                  print('')
                  print('Error: Invalid input')
                  print('Enter 1 to create an account \nEnter 2 to Log in existing account \nEnter 3 to close the bank app')

      active = False



