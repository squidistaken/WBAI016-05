"""Fast Fourier transform"""
import cmath
import math


def read_signal() -> list[int]:
    """Read signal from user input.

    Returns:
        list[int]: Signal.
    """
    input_line = input().strip()
    signal = list(map(int, input_line.split(':')[1].strip()[1:-1].split(',')))
    return signal


def discrete_fourier_transform(signal: list[int]) -> list[complex]:
    """Computes the discrete fourier transformation of a signal by using a
    Vandermonde matrix.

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

    # Compute each element of the DFT.
    for i in range(signal_len):
        value = sum(omega**(i * j) * signal[j] for j in range(signal_len))
        complex_numbers.append(value)

    return complex_numbers


def fourier_recursion(signal: list[int]) -> list[complex]:
    """Seperate function which performs the recursion for the FFT.

    Args:
        signal (list[int]): Given signal x[n].

    Returns
        list[complex]: The Fourier-transformed signals as a list of complex
        numbers.
    """
    # If length N is 1, return the FFT of the item, which is the item itself.
    N = len(signal)
    if N == 1:
        return signal

    # Perform FFT on the even and uneven indexed elements of the signal.
    even_elements = fourier_recursion(signal[0::2])
    odd_elements = fourier_recursion(signal[1::2])

    # Calculate the second part of the FFT equation.
    second_half = [cmath.exp(-2j * math.pi * k / N) * odd_elements[k]
                   for k in range(N // 2)]

    # Return both the addition and subtraction of the first half and second
    # half in the FFT equation.
    return [even_elements[k] + second_half[k] for k in range(N // 2)] \
        + [even_elements[k] - second_half[k] for k in range(N // 2)]


def fast_fourier_transform(signal: list[int]) -> list[complex]:
    """Performs a fast fourier transformation on the signal.

    Args:
        signal (list[int]): Given signal x[n].

    Returns
        list[complex]: The Fourier-transformed signals as a list of complex
        numbers.
    """
    # If length N of the signal is not a power of two, pad the input.
    n = len(signal)
    if not math.log2(n).is_integer():
        # Calculate next power of two through math.ceil
        next_power = math.ceil(math.log2(n))
        signal += [0] * ((2 ** next_power) - n)

    # Perform the recursion through separate function.
    complex_numbers = fourier_recursion(signal)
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
    complex_numbers = fast_fourier_transform(x_n)
    print_complex_numbers(complex_numbers)


if __name__ == "__main__":
    main()
