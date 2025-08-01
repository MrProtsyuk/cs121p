import turtle  

# Create System Function with iterations, axiom, and Rules being passed through
def createSystem(iter, ax, uRules):
    startString = ax
    endString = ""
    for i in range(iter):
        endString = processString(startString, uRules)
        startString = endString

    return endString

# Process String iterates through each character in the old string
def processString(oldStr, uR):
    newstr = ""
    for ch in oldStr:
        newstr = newstr + applyRules(ch, uR)

    return newstr

# Applies rules to the char, if none apply then it send the char back as itself
def applyRules(ch, rules):
    for i in rules:
        if i[0] == ch:
            return i[5:]
    return ch

# Draws the turtle
def drawSystem(t, instructions, len, ang):  
    savedInfoList = []
    for cmd in instructions:
        if cmd == 'F':
            t.forward(len)
        elif cmd == 'B':
            t.backward(len)
        elif cmd == '+':
            t.right(ang)
        elif cmd == '-':
            t.left(ang)
        elif cmd == ">":
            t.pensize(t.pensize() + 1)
        elif cmd == "<":
            t.pensize(t.pensize() - 1)
        elif cmd == '[':
            savedInfoList.append([t.heading(), t.xcor(), t.ycor()])
        elif cmd == ']':
            newInfo = savedInfoList.pop()
            t.setheading(newInfo[0])
            t.setposition(newInfo[1], newInfo[2])
        elif cmd == 'ACDEGHIJKLMNOPQRSTUVWXYZ':
            t.forward(0)


def main():
    print("""Symbols: 'F'=MoveForward, 
        'B'=MoveBackward,
        '+'=TurnRight, 
        '-'=TurnLeft, 
        '>'=PenWider, 
        '<'=PenNarrower,
        '['=StateSave, 
        ']'=StateRestore,
        'ACDEGHIJKLMNOPQRSTUVWXYZ'=TurtleIgnores""")
    iterations = int(input("Enter iterations: "))
    length = int(input("Enter length: "))
    angle = float(input("Enter angle: "))
    axiom = input("Enter axiom: ")
    loopBool = True
    userRules = []
    while loopBool:
        userInput = input("Enter new rule 'LHS -> RHS' (empty line to exit): ")
        if userInput != "":
            userRules.append(userInput)  
        else:
            loopBool = False

    userInstructions = createSystem(iterations, axiom, userRules)
    print(userInstructions)
    jeff = turtle.Turtle()
    wn = turtle.Screen()
    jeff.speed(0)
    jeff.pensize(0)
    jeff.pencolor("black")
    jeff.setposition(0, 0)
    drawSystem(jeff, userInstructions, length, angle)

    wn.exitonclick()

main()