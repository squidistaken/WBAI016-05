"""Products of sinusoids"""


def get_sinusoids_frequencies() -> list[int]:
    """Get sinusoid frequencies from user input.

    Returns:
        list[int]: List of sinusoid frequencies.
    """
    user_input = int(input())
    frequency_list = []

    while user_input != 0:
        frequency_list.append(user_input)
        user_input = int(input())

    return frequency_list


def products_of_sinusoids(frequencies: list[int]) -> list[int]:
    """Calculate the products of sinusoids.

    Args:
        frequencies (list[int]): Given frequencies.

    Returns:
        list[int]: List of calculated frequencies.
    """
    # base case: if there are no frequencies left, return [0] as there is no
    # sum.
    if not frequencies:
        return [0]

    # recursive case: compute the sums of each value in the list until we reach
    # the base case.
    rest_sums = products_of_sinusoids(frequencies[1:])

    # Ccmpute the sum for current node in frequency;
    # current_node + and - sums of node beneath
    sum_child_nodes = []
    current_frequency = frequencies[0]

    for sum_value in rest_sums:
        sum_child_nodes.append(sum_value + current_frequency)
        sum_child_nodes.append(sum_value - current_frequency)

    return sum_child_nodes


def filter_negatives(nums: list[int]) -> list[int]:
    """Filter the negative numbers in a list and only return the positive
    numbers.

    Args:
        nums (list[int]): List of integer numbers.

    Returns:
        list[int]: Filtered list of positive integer numbers.
    """
    # Convert numbers into a set (avoids duplicates), then turn them back into
    # a list of positive numbers.
    positives = set(n for n in nums if n >= 0)

    return list(sorted(positives))


def print_numbers(nums: list[int]) -> None:
    """Print numbers in a list.

    Args:
        products (list[int]): Numbers.
    """
    for n in nums:
        print(n)


def main() -> None:
    """Main routine function."""
    frequencies = get_sinusoids_frequencies()
    products = products_of_sinusoids(frequencies)
    positives = filter_negatives(products)
    print_numbers(positives)


if __name__ == "__main__":
    main()
