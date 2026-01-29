"""
Docstring for practical_learning.loops
Loops: The "Pest Detection" Log
Scenario: You have a list of sensor readings from different sections of a field. You need to scan them for a "Critical" alert.

 readings = ["Healthy", "Healthy", "Pest Detected", "Healthy", "Warning"]

Your Task: Use a for loop to iterate through the list.

If you find "Pest Detected", print "Alert sent to Farmer!" and stop the loop immediately (use break).

If it is "Healthy", just print "Section Clear".
"""


readings = ["Healthy", "Healthy", "Pest Detected", "Healthy", "Warning"]

for status in readings:
    if status == "Pest Detected":
        print("Alert sent to farmer")
        break
    if status == "Healthy":
        print("Section clear")

