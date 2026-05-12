# SHOPPING CART SYSTEM
cart = {}
while True:
      print('')
      print("SHOPPING CART SYSTEM".center(80, '='))
      print("Cart Menu")
      print('1. Display cart')
      print('2. Add item to cart')
      print('3. Remove item from Cart')
      print('4. Calculate cart price')
      print('5. Exist system')
      print('')

      #prompt user to pick an option
      try:
            choice = int(input('Pick a option from 1 - 5: '))

            if choice < 1 or choice > 5:
                  print('Please select an option from 1 -5')
                  continue
      except ValueError:
            print('Invalid option')
            continue

      if choice == 1:
            if cart == {}:
                  print('Cart is empty')
                  continue
            else:
                  print('')
                  print('Cart Content'.center(20, '='))
                  for item, details in cart.items():
                        print(f'Item name: {item}')
                        print(f'Item price: {details['price']}')
                        print(f'Item quantity: {details['quantity']}')
                        print('---------------------------')
      
      elif choice == 2:
            while True:
                  # Get and validate the item name
                  cart_item = input('Enter the name of item to be added in the cart: ').strip().lower()
                  if cart_item == '':
                        print('Cart item name can\'t be empty')
                        continue
                  elif cart_item in cart:
                        print('Item already exists')
                        update = input('Do you want to update price or quantity? (yes or no)')
                        if update.strip().lower() == 'yes':
                              pass
                        elif update.strip().lower() =='no':
                              break
                        else:
                              break
                  
                  # Get and validate the item price
                  while True:
                        try:
                              cart_item_price = int(input('Enter price of item: '))
                              if cart_item_price <= 0:
                                    print('Item price should be greater than zero')
                                    continue
                        except ValueError:
                              print('Invalid price format ')
                              continue

                  # Get and validate the item quantity
                        while True:
                              try:
                                    cart_item_quantity = int(input('Enter quantity of item: '))
                                    if cart_item_quantity <= 0:
                                          print('Item quantity should be greater than zero')
                                          continue
                              except ValueError:
                                    print('Invalid quantity format ')
                                    continue
                  # add item, price and quantity to cart
                              cart[cart_item] = {
                                    'price' : cart_item_price,
                                    'quantity' : cart_item_quantity
                              }
                              break
                        break
                  
                  #prompt user whether to add another item to cart
                  next_item = input('Do you want to add another item? (yes or no): ')

                  if next_item.strip().lower() == 'yes':
                        continue
                  elif next_item.strip().lower() == 'no':
                        break
                  else:
                        print('Invalid response')
                        break
      
      elif choice == 3:
            if cart == {}:
                  print('Cart is empty')
            else:
                  while True:
                        # Get the item name to be removed
                        remove_item = input('Enter item to be removed or Enter "Q" to quit: ')
                        if remove_item.strip().lower() == 'q':
                              break
                        elif remove_item in cart:
                              cart.pop(remove_item)
                              print(f'{remove_item} successfully removed from cart')
                              break
                        else:
                              print('Item not found in cart')
                              continue
      elif choice == 4:
            # Set initial price to 0
            total_price = 0
            if cart == {}:
                  print('Cart is empty')
                  continue
            else:    
                  # loop through the prices in the cart to get the total price            
                  for item, details in cart.items():
                        total_price += details['price'] * details['quantity']
            
            print(f'The total price of items in cart is: ${total_price}')
            continue
      else:
            #Exist the cart if the user choice is 5
            print('You existed the system, Have a nice day 👋')
            break





