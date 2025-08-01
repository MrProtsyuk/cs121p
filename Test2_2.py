# Function that writes the students to file
def writeStudents(sD):
    print('Writing output file "students.txt"...')
    # Initial try statment, tries to open a file
    try:
        writeFile = open("students.txt", "w")
        # Second try statement, loops through studentDict and writes data to the file
        try:
            for i in sD:
                dataline = (f"{i}: ")
                for j in sD[i]:
                    dataline = dataline + (f"{j} ")
                dataline = dataline.replace("--", ", ")
                writeFile.write(f"{dataline}\n")
            print("Output processed")
        # Closes wrtieFile
        finally:
            writeFile.close()
    
    # Catches an IOError
    except IOError:
        print("Error: students.txt can't be opened for output.")
        print("Program exiting now...")

# Main Function
def main():
    print('Reading input file "classes.txt"...')
    studentDict = {}
    list_string = ""
    # Initial try statement, trying to open the file
    try:
        readFile = open("classes.txt", "r")
        print("Input processed")
        line = readFile.readline()
        # while loop that goes through line by line and adds each line into a string
        while line:
            list_string = list_string + line
            line = readFile.readline()

        # removes an \n char
        list_string = list_string.replace("\n", " ")
        # replaces ", " with -- which will help with seperating the names later
        list_string = list_string.replace(", ", "--")
        # Helps format string to be in a line by line format
        list_string = list_string.replace("  ", "\n")
        # Splits string into a list of objects
        list_string = list_string.split("\n")

        # Removes any empty string within the list
        while '' in list_string:
            list_string.remove('')
        
        # Second try statment, loops thorugh and splits the classes and names, and appends items to the studentDict
        try:
            for i in (list_string):            
                aClass, names = i.split(': ')
                names = names.split()
                for name in names:
                    if name not in studentDict:
                        studentDict[name] = []
                    studentDict[name].append(aClass)
        
            # Calls writeStudents Function        
        finally:
            writeStudents(studentDict)

    # Catching an IOError 
    except IOError:
        print("Error: classes.txt does not exist or it can't be opened for input.")
        print("Program exiting now...")

main()

