import pandas

# Functions go here

def num_check(question, num_type, minimum=0, exit_code=None):
    """Checks the user enters an integer or float greater than
    the minimum value, or the optional exit code."""

    # Set up the correct error message and conversion type
    if num_type.lower() == "integer":
        error = f"please enter an integer greater than {minimum}."
        change_to = int
    else:
        error = f"Oops - please enter a number greater than {minimum}."
        change_to = float

    while True:
        response = input(question).lower()

        # Check for the optional exit code (e.g. pressing Enter)
        if response == exit_code:
            return response

        try:
            # Convert the response to the correct type
            response = change_to(response)

            # Check that it is greater than the minimum
            if response > minimum:
                return response
            else:
                print(error)

        except ValueError:
            print(error)


def make_statement(statement, decoration):
    """Emphasises headings by adding decoration
    at the start and end"""

    return f"{decoration * 3} {statement} {decoration * 3}"


def instructions():
    print(make_statement("Instructions", "ℹ️"))

    print('''

For each ticket holder enter ...
- Their name 
- Their age
- The payment method (cash / credit)

The program will record the tickets sale and calculate the 
ticket cost (and the profit)

Once you have either sold all of the tickets or entered the
exit code ('xxx'), the program will display the ticket
sales information and write the data to a text file.

It will also choose one lucky ticket holder who wins the
draw (their ticket is free).

''')


def not_blank(question):
    """Checks that a user response is not blank."""

    while True:
        response = input(question)

        if response != "":
            return response

        print("Sorry - this can't be blank.")


def string_check(question, valid_answers):
    """Checks the user enters one of the valid answers."""

    while True:
        response = input(question).lower()

        if response in valid_answers:
            return response

        print(f"Please choose from {valid_answers}")



# Main Routine

print (make_statement("Price Comparison Tool", "-"))

# Ask user if they want to see the instructions
# display them if necessary
print()
# want_instructions = string_check("Do you want to see the instructions? ")
#
# if want_instructions == "yes":
#     instructions()

# lists to hold ticket details
all_names = []
all_prices = []
all_amount = []
all_units = []
all_unit_prices = []

price_comparison_dict = {
    'Name': all_names,
    'Price': all_prices,
    'Amount': all_amount,
    'Unit': all_units,
    'Unit Price': all_unit_prices,
}



while True:
    # Get product name
    print("----------------------------------")
    name = not_blank("Product name: ")

    # Allow the user to finish entering products
    if name.lower() == "xxx":
        break

    # Get price
    price = num_check("Price: $", "float")

    # Get amount
    amount = num_check("Amount: ", "float")

    # Get unit
    unit = string_check("Unit (L, mL, Kg, g, each): ",
                        ["l", "ml", "kg", "g", "each"])
    print()

    # Convert small units into larger units
    if unit == "ml":
        amount = amount / 1000
        unit = "L"

    elif unit == "g":
        amount = amount / 1000
        unit = "Kg"

    # Calculate unit price
    unit_price = price / amount

    print(f"{name}, {amount}, ${price}, {unit_price} / {unit}")

    # add name, ticket cost and surcharge to total cost
    all_names.append(name)
    all_prices.append(price)
    all_amount.append(amount)
    all_units.append(unit)
    all_unit_prices.append(unit_price)

# Combines all the lists into a single table.
# Each list becomes one column
price_comparing_frame = pandas.DataFrame(price_comparison_dict)

print("data frame")
print(price_comparing_frame)


print()
#
# sorting_items = item_df.sort_values(by='age')
# print("new")
# print(sorting_items)











