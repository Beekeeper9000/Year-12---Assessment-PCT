def make_statement(statement, decoration):
    """Emphasises headings by adding decoration
    at the start and end"""

    print(f"{decoration * 3} {statement} {decoration * 3}")


def instructions():
    make_statement("Instructions", "ℹ️")

    print('''

The user enters the amount of money they have on hand to create a budget.
They than enter information on a list of products they 
want to buy and the program automatically tells them the unit price 
for each item.

To stop entering items to the list, enter (xxx) to exit and end the list.

The program will record the tickets sale and calculate the 
best 

''')


def yes_no(question):
    """Checks that users enter yes / y or no / n to a question"""

    while True:
        response = input(question).lower()

        if response == "yes" or response == "y":
            return "yes"
        elif response == "no" or response == "n":
            return "no"
        else:
            print("Please enter yes (y) or no (n).\n")

# Main routine goes here

make_statement("Price comparison tool", "💰")

print()
want_instructions = yes_no("Do you want to see the instructions? ")

if want_instructions == "yes":
    instructions()

print()
print("program continues...")
