"""
Scenario: A soil moisture sensor returns a value between 0 and 100. To save water, you only irrigate if:

The moisture is less than 30% AND the temperature is above 25°C.

OR if the moisture is less than 10% regardless of temperature.

Your Task: Write a script where you define moisture and temperature variables. Use logical operators (and, or, <) to print True if the pump should turn on, and False otherwise.

"""

moisture_sensor_value = 27

temperature = 29

if (moisture_sensor_value < 10) or (moisture_sensor_value < 30 and temperature > 25):
    print("True")
else:
    print("False")