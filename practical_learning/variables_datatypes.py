"""
1. Variables & Data Types: The "Farmer's Inventory"
Scenario: You are building an app for an organic farm. You need to store the following data for one harvest:

The name of the crop (String)

The weight in kilograms (Float)

Whether it is "Organic Certified" (Boolean)

The price per kg (Integer)

Your Task: Create these variables, calculate the total value of the harvest (weight × price), and print a summary sentence like:

"We harvested 50.5kg of Tomatoes. Total Value: $505. Organic: True"

"""

#variables
crop_name = "tomatoes"
weight_of_crop = 50.5
organic_certified = True
price_per_kg = 10

print(f"we harvested {weight_of_crop} of {crop_name}.Total Value:${weight_of_crop*price_per_kg}.Organic:{organic_certified}")