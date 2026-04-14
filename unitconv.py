#welcome and show options

print("Welcome to the unit conversion center")
    

conversions = {
    "1": ("Metres",1),
    "2": ("Centimetres",0.01),
    "3": ("Feet",0.3048),
    "4": ("Inches",0.0254),
    "5": ("Kilometres",1000),
    "6": ("Miles",1609.34),
    "7": ("Yards",0.9144)
}  

##for more than one type of unit, it would be a better option to separate the units into their own group, like distance, or time.

for num, (unit, _) in conversions.items():
    print(f"{num} -> {unit}")

#gather inputs
##maybe add error handling for invalid inputs, and also for non-numeric values.

inp1 = input("Select your primal unit:")
inp2 = input("Select your desired unit:")

#cchecking user's inputs

if inp1 and inp2 in conversions and inp1 != inp2:
    print(f"You have chosen to convert {conversions[inp1][0]} to {conversions[inp2][0]}.")

elif inp1 == inp2:
    print("The units are the same, no conversion needed.")
    exit()

else:
    print("Invalid conversion selection. Please choose from the available options.")
    exit()

value = float(input("Enter the value you want to convert:"))

#calculation

factor_x = conversions[inp1][1]
factor_y = conversions[inp2][1]

converted_value = round(value * (factor_x / factor_y), 2)

#answer

from time import sleep

print("Calculating...")

sleep(1)

print(f"{value} {conversions[inp1][0]} is equal to {converted_value} {conversions[inp2][0]}.")