# main.py

# ----- Math Utils -----
import math_utils
from math_utils import square

print("Add:", math_utils.add(10, 5))
print("Subtract:", math_utils.subtract(10, 5))
print("Square:", square(6))

# ----- String Utils -----
import string_utils

text = "python modules assignment"

print("Capitalized:", string_utils.capitalize_words(text))
print("Reversed:", string_utils.reverse_string(text))
print("Word Count:", string_utils.word_count(text))

# ----- Package Imports -----
import shop_package.discount as disc
from shop_package.billing import calculate_total

prices = [100, 200, 300]

print("Discounted Price:", disc.apply_discount(1000, 10))
print("Flat Discount:", disc.flat_discount(500))
print("Total Bill:", calculate_total(prices))
