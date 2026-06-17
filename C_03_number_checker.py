# Functions go here
def num_check(question, num_type, minimum=0, exit_code=None):
    """Checks users enter an integer / float that is more than
    zero (or the optional exit code) """

    if num_type == "integer":
        error = f"Oops - please enter an integer more than {minimum}."
        change_to = int
    else:
        error = "Oops - please enter a number more than zero."
        change_to = float

    while True:
        response = input(question).lower()

        # check for the exit code
        if response == exit_code:
            return response

        try:
            # Change the response to an integer and check that it's more than zero
            response = change_to(response)

            if response > minimum:
                return response
            else:
                print(error)

        except ValueError:
            print(error)


# Main Routine goes here

# loop for testing purposes
# while True:
#     print()
#
#     my_float = num_check(f"Please enter a number more than 0: ", "float")
#     print(f"Thanks. You chose {my_float}")
#     print()
#     my_int = num_check("Please enter an integer more than 0: ",
#                        "integer", "")
#     if my_int == "":
#         print("You have chosen infinite mode. ")
#     else:
#         print(f"You chose {my_int}")

budget = num_check("What is your budget? ", "float", 10)
