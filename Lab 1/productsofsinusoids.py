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
def calculate_product(frequencies: list[int]) -> list[int]:
    """docstring
    """
    # this is the base case
    # if there are no frequencies left, return 0, since there is no sum.
    if not frequencies:
        return [0]

    # recursive case; compute the sums of each value in list frequencies
    # until we reach base case
    rest_sums = calculate_product(frequencies[1:])

    # compute sum for current node in frequency, that is
    # current_node + sums of nodes beneath
    sum_child_nodes = []
    current_frequency = frequencies[0]
    for sum_value in rest_sums:
        sum_child_nodes.append(sum_value + current_frequency)
        sum_child_nodes.append(sum_value - current_frequency)

    return sum_child_nodes


def filter_negatives(products: list[int]) -> list[int]:
    """Filter the negative numbers and only return the positive numbers
    k cool thanks
    """
    # turn products into a set to avoid duplicates and then turn it back into
    # a list for iteration in print_products
    positives = set(product for product in products if product >= 0)
    return list(sorted(positives))


def print_products(products: list[int]) -> None:
    """docstirng
    """
    for product in products:
        print(product)


if __name__ == "__main__":
    frequencies = get_sinusoids_frequencies()
    products = calculate_product(frequencies)
    positives = filter_negatives(products)
    print_products(positives)
