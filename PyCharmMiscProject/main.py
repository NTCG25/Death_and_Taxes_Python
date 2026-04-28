import math
from cooked_input import get_float

price = get_float(prompt="Enter your price")

stateTax = get_float(prompt="Enter your state tax: ")

stateTax_conversion = stateTax / 100

finalPrice = str(math.ceil(price + (price * stateTax_conversion)))

print("Your total is: " + "$" + finalPrice + " Taxes, Am I right?!?")


