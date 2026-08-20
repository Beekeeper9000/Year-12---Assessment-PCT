import pandas


def num_check(question, num_type, minimum=0, exit_code=None):
    """
    Checks that the user enters an integer or float
    greater than the minimum value.
    """

    # Set up the correct error message and conversion type
    if num_type.lower() == "integer":
        error = f"Please enter an integer greater than {minimum}."
        change_to = int
    else:
        error = f"Oops - please enter a number greater than {minimum}."
        change_to = float

    # Keep asking until the user enters a valid number
    while True:

        response = input(question).lower()

        # Check for the optional exit code
        if response == exit_code:
            return response

        try:
            # Convert the response into an integer or float
            response = change_to(response)

            # Check that the number is greater than the minimum
            if response > minimum:
                return response

            else:
                print(error)

        except ValueError:
            # This happens if the user enters something
            # that cannot be converted into a number
            print(error)


def make_statement(statement, decoration):
    """
    Creates a decorated heading for the program.
    """

    return f"{decoration * 3} {statement} {decoration * 3}"


def instructions():
    """
    Displays the instructions for the Price Comparison Tool.
    """

    print(make_statement("Instructions", "ℹ️"))

    print("""
For each product enter:

- The product name
- The price
- The amount
- The unit (L, mL, Kg, g, or each)

The program will calculate the unit price of each product.

The program will then display all of the
products in a table.

Enter 'xxx' as the product name when you
have finished entering products.

Once this is done, the user enters their budget, than the 
program will recommend the best option based off user budget 
and unit price of items.
""")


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


def not_blank(question):
    """
    Checks that the user enters something
    and doesn't leave the answer blank.
    """

    while True:

        response = input(question)

        # Check that the response isn't blank
        if response != "":
            return response

        print("Sorry - this can't be blank.")


def string_check(question, valid_answers):
    """
    Checks that the user enters one of
    the valid answers.
    """

    while True:

        response = input(question).lower()

        # Check whether the answer is in the list
        # of valid answers
        if response in valid_answers:
            return response

        print(f"Please choose from {valid_answers}")



# ---Main Routine---

# Display the program title
print(make_statement("Price Comparison Tool", "-"))

print()


# --Instructions--

# Ask the user whether they want to see
# the instructions

want_instructions = string_check(
    "Do you want to see the instructions? (yes/no): ",
    ["yes", "no"]
)

# Display instructions if the user selected yes
if want_instructions == "yes":
    instructions()


# --Create empty list--

# These lists will store the information
# for each product.

all_names = []
all_prices = []
all_amount = []
all_units = []
all_unit_prices = []


# --Create dictionary--

# This dictionary connects the list data
# to the column names that Pandas will use.

price_comparison_dict = {
    "Name": all_names,
    "Price": all_prices,
    "Amount": all_amount,
    "Unit": all_units,
    "Unit Price": all_unit_prices
}


# --Product input--

# Keep asking the user for products
# until they enter "xxx".

while True:

    print()
    print("----------------------------------")

    # Get the product name
    name = not_blank("Product name: ")

    # Allow the user to finish entering products
    if name.lower() == "xxx":
        break


    # --Get price--

    # Ask the user for the product price
    price = num_check("Price: $", "float")


    # --Get amount--

    # Ask the user for the amount of product
    amount = num_check("Amount: ", "float")


    # --Get unit--

    # Ask the user which unit the product uses
    unit = string_check(
        "Unit (L, mL, Kg, g, each): ",
        ["l", "ml", "kg", "g", "each"]
    )

    print()


    # --Unit conversion--

    # Convert millilitres into litres

    if unit == "ml":

        amount = amount / 1000
        unit = "L"


    # Convert grams into kilograms

    elif unit == "g":

        amount = amount / 1000
        unit = "Kg"


    # --Calculate unit price--

    # Calculate the price for one unit

    unit_price = price / amount


    # Display the product information
    print(
        f"{name}, {amount}, ${price:.2f}, "
        f"${unit_price:.2f} / {unit}"
    )

    # --Store product information--

    # Add the information to the lists

    all_names.append(name)
    all_prices.append(price)
    all_amount.append(amount)
    all_units.append(unit)
    all_unit_prices.append(unit_price)


# --Create panda dataframe--

# Combine all the lists into a Pandas DataFrame.
#
# Each list becomes a column in the table.

price_comparing_frame = pandas.DataFrame(price_comparison_dict)


# --Display dataframe--

print()
print(make_statement("Product Information", "-"))

print(price_comparing_frame)


# --Sort items--

# Sort the products from the cheapest
# unit price to the most expensive.

sorting_items = price_comparing_frame.sort_values(
    by="Unit Price"
)


# Display the sorted products
print()
print(make_statement("Products Sorted by Unit Price", "-"))

print(sorting_items)

# --Get user budget--

# Ask the user how much money they have available
budget = num_check("How much money do you have? $", "float")


# --Find affordable products--

# Find products that the user can afford
affordable_items = price_comparing_frame[
    price_comparing_frame["Price"] <= budget
]

# --Recommend best item--

# Check if the user can afford at least one product
if affordable_items.empty:

    print()
    print("Sorry, you cannot afford any of the products.")

else:

    # Sort affordable products by unit price
    # Cheapest unit price will be first
    affordable_items = affordable_items.sort_values(
        by="Unit Price"
    )

    # Select the first product
    best_item = affordable_items.iloc[0]

    # Display the recommendation
    print()
    print(make_statement("Recommendation", "-"))

    print(f"Recommended product: {best_item['Name']}")
    print(f"Price: ${best_item['Price']:.2f}")
    print(
        f"Unit price: ${best_item['Unit Price']:.2f} "
        f"per {best_item['Unit']}"
    )

    print(
        f"Money remaining: "
        f"${budget - best_item['Price']:.2f}"
    )