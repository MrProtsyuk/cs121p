# This Program is the fifth assignment in the CS121P.2 Course in FA2024
# This Program should approximate a circle based on the radius value given by the user; if value is zero then program quits.

# Generates the "approximation" of a circle
def graphCircle(r):
    # Initializing y as the negative radius

    # A nested loop that iterates through the radius values 
    for y in range(-r, r+1):
        valueHolder = ""
        for x in range(-r, r + 1):
            # checks to see if i^2 + y^2 is smaller or equal to radius^2
            if (x ** 2) + (y ** 2) <= r ** 2:
                valueHolder += "* "
            else:
                valueHolder += "  "
        print(valueHolder)
        # y = y + 1
        

# Main function that contains the prompt for the user
# Continue in a while loop until the user inputs zero
def main():
    userPrompt = True
    while userPrompt:
        userInput = int(input("Enter positive integer radius (0 to quit): "))
        if userInput != 0:
            # Sends value to graphCircle function
            graphCircle(userInput)
        else:
            userPrompt = False

    print("Quitting program now...")
main()