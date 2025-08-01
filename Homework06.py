# This Program is the sixth assignment in the CS121P.2 Course in FA2024
# This Program should take input from the user,
# and output a madlib type game in the terminal.
import random

# Hey diddle diddle madlib
def heyDiddleDiddle():
    print("Enter (^madlib^): Hey diddle diddle, the (^noun^) and the fiddle, The (^noun^) (^past-tense verb^) over the moon, The (^adjective^) (^noun^) (^past-tense verb^) to see such fun, And the (^noun^) (^past-tense verb^) away with the spoon!")
    line_indent = int(input("Enter number of blank lines to hide the madlib: "))
    print(line_indent * "\n")
    noun_01 = input("Enter noun: ")
    noun_02 = input("Enter noun: ")
    past_tense_verb_01 = input("Enter past-tense verb: ")
    adjective = input("Enter adjective: ")
    noun_03 = input("Enter noun: ")
    past_tense_verb_02 = input("Enter past-tense verb: ")
    noun_04 = input("Enter noun: ")
    past_tense_verb_03 = input("Enter past-tense verb: ")
    print(f"Hey diddle diddle, the {noun_01} and the fiddle, The {noun_02} {past_tense_verb_01} over the moon, The {adjective} {noun_03} {past_tense_verb_02} to see such fun, And the {noun_04} {past_tense_verb_03} away with the spoon!")

# Proper name madlib with example with typos
def properName():
    print("Enter (^madlib^): (^Proper Name^) is (^adjective^) whenever (^phrase^). This ^)example(^ has typos.")
    line_indent = int(input("Enter number of blank lines to hide the madlib: "))
    print(line_indent * "\n")
    proper_name = input("Enter proper name: ")
    adjective = input("Enter adjective: ")
    phrase = input("Enter phrase: ")
    print(f"{proper_name} is {adjective} whenever {phrase}. This ^)example(^ has typos.")


def main ():
    # Randomly choosing between the two statements given in the example
    choice = random.randrange(1,3)
    if choice == 1:
        heyDiddleDiddle()
    else:
        properName()

main()

# def main():
#     user_list = []
#     user_madlib = input("Enter a (^madlib^): ")
#     user_space = int(input("How many lines would you like to indent?: "))
#     print("\n" * user_space)
#     user_list = user_madlib.split()
#     for i in range(len(user_list)):
#         if "(^" in user_list[i]:
#             word = user_list[i][2:-2]
#             user_prompt = input(f"Please type a {word}: ")
#             user_list[i] = user_prompt
           
#     user_string = " ".join(user_list)
#     print(user_string)
# main()