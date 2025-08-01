# writeClasses function writes sorted classes to classes.txt
def writeClasses(sD):
    print('Writing output file "classes.txt"...')
    # First try statement: Tries to open a file
    try:
        writeFile = open("classes.txt", "w")
        # Second try statement: writes data to the file
        try:
            for i in sD:
                dataline = (f"{i}:\n")
                for j in sD[i]:
                    dataline = dataline + (f"{j}\n")
                writeFile.write(f"{dataline}\n")
            print("Output processed")
        # Finally Statement: Always closes the file
        finally:
            writeFile.close()
    # Looks to catch an IO Error if the file cant be opened.
    except IOError:
        print("Error: classes.txt can't be opened for output.")
        print("Program exiting now...")


# Main Function; Reads Given sample text, breaks apart, 
# reorganizes, and sends new dict to writeclasses function
def main():
    print('Reading input file "students.txt"...')
    studentDict = {}
    classDict = {}
    # First try statement: tries to open the file and split the data
    try:
        readFile = open("students.txt", "r")
        line = readFile.readline()
        while line:
            names, classes = line.split(":")
            classes = classes.split()
            studentDict[names] = classes
            line = readFile.readline()
        # Second try statement: reorganizes data and sends it to writeclasses function
        try:
            for name, classes in studentDict.items():
                for aClass in classes:
                    if aClass in classDict:
                        classDict[aClass].append(name)
                    else:
                        classDict[aClass] = [name]
            
            sortedClasses = dict(sorted(classDict.items()))
            print("Input Processed")
            writeClasses(sortedClasses)
        # Finally Statement: Always Closes file
        finally:
            readFile.close()
    # Looks to catch an IO Error if the file cant be opened.
    except IOError:
        print("Error: students.txt does not exist or it can't be opened for input.")
        print("Program exiting now...")

main() 