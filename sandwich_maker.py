import pyinputplus as pyip

prices = {'wheat': 2,
    'white': 1,
    'sourdugh': 3,
    'chicken': 2,
    'turkey': 3,
    'ham': 1,
    'tofu': 2,
    'cheddar': 3,
    'swiss': 2,
    'mozzarella': 1,
    'mayo': 1,
    'mustard': 1,
    'salad': 0,
    'tomato': 1,
    'none': 0,
          }
while True:
    bread = pyip.inputMenu(['wheat', 'white', 'sourdough'], 'What type of bread would you like to get?\n')
    protein = pyip.inputMenu(['chicken', 'turkey', 'ham', 'tofu'], 'What type of protein do you prefer?\n')
    cheese = pyip.inputYesNo(yesVal='yes', noVal='no', prompt='Do you want cheese?\n')
    if cheese == 'yes':
        cheese_type = pyip.inputMenu(['cheddar', 'swiss', 'mozzarella'], 'What kind of cheese would you like?:\n')
    else: 
        cheese_type = 'none'
    topping = pyip.inputYesNo(yesVal='yes', noVal='no', prompt='Would you like some topping?:\n')
    if topping == 'yes':
        topping_types = pyip.inputMenu(['mayo', 'mustard', 'salad', 'tomato'], 'What kind of topping would you like?:\n')
    else:
        topping_types = 'none'
    amount = pyip.inputInt(min=1, prompt='How many sandwiches would you like to get?\n')

    total = (prices[bread] + prices[protein] + prices[cheese_type] + prices[topping_types]) * amount
    print(f'The final price of your order is: {total}')
    break




