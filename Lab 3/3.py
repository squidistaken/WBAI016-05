"""Inverse DFT using Vandermonde matrix"""
import cmath


def read_signal() -> list[int]:
    """Read signal from user input.

    Returns:
        list[int]: Signal.
    """
    input_line = input().strip()
    signal = list(map(int, input_line.split(':')[1].strip()[1:-1].split(',')))
    return signal


def inverted_discrete_fourier_transform(signal: list[int]) -> list[complex]:
    """Computes the inverse discrete fourier transformation of a signal by
    using a Vandermonde matrix.

    Args:
        signal (list[int]): Given signal x[n].

    Returns:
        list[complex]: The Fourier-transformed signals as a list of complex
        numbers.
    """
    signal_len = len(signal)

    # Get primitive n-th root of unity.
    omega = cmath.exp(-2j * cmath.pi / signal_len)
    complex_numbers = []

    # Compute each element of the inverse DFT.
    for i in range(signal_len):
        value = sum(omega**(i * j) * signal[j] for j in range(signal_len))

        # Normalisation by dividing value by signal length.
        complex_numbers.append(value / signal_len)

    return complex_numbers


def print_complex_numbers(numbers: list[complex]) -> None:
    """Prints formatted complex numbers.

    Args:
        expressions (list[complex]): List of complex numbers.
    """
    for n in numbers:
        real = round(n.real, 2)
        imag = round(n.imag, 2)
        real_format = f"{real:.2f}"
        imag_format = f"{abs(imag):.2f}"
        sign = "+" if imag >= 0 else "-"
        print(f"{real_format}{sign}j{imag_format}")


def main() -> None:
    """Main function loop."""
    x_n = read_signal()
    complex_numbers = inverted_discrete_fourier_transform(x_n)

    print_complex_numbers(complex_numbers)


if __name__ == "__main__":
    main()
