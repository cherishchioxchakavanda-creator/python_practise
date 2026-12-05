"""
The module calculates a person's Body Mass Index (BMI) based on their weight and height.
It provides functions to compute BMI and 
categorize the result into different health categories.
"""
def bmi_calculator(weight_lb, height_inc):
    """
    Calculates and returns the BMI using the fomula 
    bmi = (weight_lb*720)/(height_inc**2)
    """
    bmi = (weight_lb * 720) / (height_inc ** 2)
    return bmi

def display_health_range(bmi):
     """
    Determines and prints whether the calculated BMI falls 
    below, within, or above the healthy range (19-25 inclusive).
    """
     if bmi >= 19 and bmi <= 25:
         print(f"Your BMI is {bmi:.2f} and within the healthy range.")
     elif bmi < 19:
         print(f"Your BMI is {bmi:.2f} and below the healthy range.")
     else:
         print(f"Your BMI is {bmi:.2f} and above the healthy range.")  

def main():
    """
    Main function to orchestrate user input, calculation, and results.
    """
    print("--- Body Mass Index (BMI) Calculator ---")
    
    # Prompting the user to enter their weight and height
    weight_lb = float(input("Enter your weight in pounds: "))
    height_inc = float(input("Enter your height in inches: "))
    
    # Calculate the BMI by calling the calculation function
    user_bmi = bmi_calculator(weight_lb, height_inc)
    
    # Evaluate and display the health message
    display_health_range(user_bmi)


# This ensures the code runs when executed directly, but won't conflict
# if imported as a module later.
if __name__ == "__main__":
    main()