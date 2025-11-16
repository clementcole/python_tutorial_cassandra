#!/usr/bin/env python3
"""
1. Input, Process, Output
    [Input] ----> [Process] ----> [Output]

2. Basic Python syntax   
    Input syntax: 
        name = input("Please Enter your name: ")
    Output Syntax:
        print(f"Hello {name}")

3. Data types 
    Bit: [0, 1]
    Character: ['a', 'b', 'c', 'd', ......, '0', '1', '2', ]
    String: [combination of characters]
    Integer: [-inf, +inf], [-500000000, +50000000], 32, 64, 8bit, 
    Float: [-floating, +floating],  32bit
    Double: [], 64bit

4. Simple calculations 


5. Formatting output   
    Formation:
        stringVariable = "String Literal"
        numericalVariable = 1
        floatVariable = 10.5

        formattedVariable = f"This is the string variable: {stringVariable}, 
        also numericalVariable: {numericalVariable}, 
        floatVariable: {floatVariable}"
        print(formattedVariable)
"""


"""
General 
    Input -> Process -> Output

A: Miles to Kilometers 
    Mathematically: 1mile -> 1.6Km
    Algorith:
        1. x miles = 1.6 * (Y km)

        Valid Inputs: {Integers or Decimals}
        Outputs: {Integers or Decimals}

    Pseudocode:
        input:
            p1: Prompt: "Please enter the value of distance in miles that you want to convert to kilometers?"
            p2: Store the value of this input into a variable X. 

        process:
            p3: Declare an output variable called "kilometers"
            p4: Initialize that variable to -1
            p6: Multiply the input from p2 and assign the output to kilometers. 

"""


"""
B: Fahrenheit to Celsius
        x Fahrenheit = ((x - 32) * 5/9) Degree Celius
"""


"""
C: Gallons to liters
        x Gallons = (3.9 * x) Liters
"""


"""
D: Pounds to Kilograms:
        x lbs = (0.45 * x) kg
    

E: Inches to cm 
        x inches = (2.54 * x) cm     

"""



#a
print("Implementation of Lab2.a")
x = input("Please enter the value of distance in miles that you want to convert to kilometers?")
kilometers = (float(x) / 1.6)
print(f"{x} miles = {kilometers} km")


#b
print("Implementation of Lab2.b")


#c
print("Implementation of Lab2.c")



#d
print("Implementation of Lab2.d")

































