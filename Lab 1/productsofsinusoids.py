import math


def get_sinusoids_frequencies() -> list[int]:
    """Takes the input from the user resembling frequencies of
    one of the sinusoids in the product and stores it in a list
    for later use.

    Returns:
        list of ints resembling different frequencies from the
        sinusoids in the product.
    """
    user_input = int(input())
    frequency_list = []

    while user_input != 0:
        frequency_list.append(user_input)
        user_input = int(input())

    return frequency_list


# rename this function to something more clever
def do_math(frequencies: list[int]) -> list[int]:
    """
    input:
    100
    100
    100
    0
    output:
    100
    300

    calculation:
    100 + 100 + 100 = 300
    100 + 100 - 100 = 100
    100 - 100 + 100 = 100
    100 - 100 - 100 = -100 <- excluded since negative
    """



fre = get_sinusoids_frequencies()
do_math(fre)
