"""Nyquist rate"""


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


def nyquist_rate(frequencies: list[int]) -> int:
    """Calcualte nyquist rate.

    Args:
        frequencies (list[int]): Frequnecies.

    Returns:
        int: Nyquist rate.
    """
    return sum(frequencies) * 2


def main() -> None:
    """Main routine function."""
    frequencies = get_sinusoids_frequencies()
    print(nyquist_rate(frequencies))


if __name__ == "__main__":
    main()
