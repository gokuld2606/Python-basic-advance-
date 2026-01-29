"""
Docstring for practical_learning.conditionals
Scenario: An e-commerce site offers discounts based on the total bill:
If the bill is 500, apply a 20% discount.
If the bill is between \200 and 500, apply a 10% discount.Otherwise, no discount.
Your Task: Create a variable original_price. 
Write an if-elif-else block to calculate the final_price and print: "Your final total is [price]".
"""

original_price = float(int(input("Enter the original price:")))

if original_price >= 500:
    final_price = original_price * 0.8
elif 200<= original_price < 500:
    final_price = original_price * 0.9 
else:
    final_price = original_price

print(f"Your final total is ${final_price}")
