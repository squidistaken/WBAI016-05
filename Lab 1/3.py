"""Sum of sinusoids of the same frequency"""
import math


def take_sinusoids_input() -> tuple[int, list[float]]:
    """Takes the sinusoids inputs and maps them onto variables
    so they can be used for the calculations.

    Returns:
        tuple of frequency (int) and a list of n sinusoids
        that contains a tuple (Ai, ϕi) for the i-th sinusoid
        in the list.
    """
    frequency, n_sinusoids = map(int, input().split())
    sinusoids_list = []
    for count in range(n_sinusoids):
        amplitude, phase = map(float, input().split())
        sinusoids_list.append((amplitude, phase))

    return frequency, sinusoids_list


def convert_to_polar(x: int, y: int) -> tuple[float]:
    """Calculates the Polar cordinate (r, theta) from a
    Cartesian coordinate (x, y).

    Args:
        x (int): x-coordinate of the Cartesian coordinate.
        y (int): y-coordinate of the Cartesian coordinate.

    Returns:
        tuple of floats representing r and theta.
    """
    r = math.sqrt(x**2 + y**2)
    theta = math.atan2(y, x)
    return r, theta


def convert_to_cartesian(r: float, theta: float) -> tuple[float]:
    """Calculates the Cartesian coordinate (x, y) from a
    Polar coordinate (r, theta).

    Args:
        r (float): r of the Polar coordinate.
        theta (float): y-coordinate of the Cartesian coordinate.

    Returns:
        tuple of floats representing r and theta.
    """
    x = math.cos(theta) * r
    y = math.sin(theta) * r
    return x, y


def calculate_signal(sinusoids: list[tuple[float]]) -> tuple[float]:
    """Calculates the amplitude A and phase ϕ of signal
    a given list of sinusoids with the same frequency.

    Args:
        sinusoids: list containing the amplitude Ai and phase ϕi
                   for the i-th sinusoid in the list.

    Returns:
        tuple of floats (amplitude, phase) of the signal
        as a result of the sum of the given sinusoids."""
    real_sum, complex_sum = 0, 0

    # loop through all sinusoids and add their phasors together
    for amplitude, phase in sinusoids:
        real, complex_n = convert_to_cartesian(amplitude, phase)
        real_sum += real
        complex_sum += complex_n

    # convert the phasor sum back to polar coordinate
    amplitude, phase = convert_to_polar(real_sum, complex_sum)
    return amplitude, phase


def format_signal(amplitude: float, phase: float, frequency: int) -> str:
    """Formats the signal as an function of x(t) given
    the arguments amplitude A, phase ϕ and frequency f as
    x(t)=Acos(2πft+ϕ).

    Arguments:
        amplitude (float): the amplitude of the sinusoid.
        phase (float): the phase of the sinusoid.
        frequency (int): the frequency of the sinusoid.

    Returns:
        formatted string of x(t) as: x(t)=Acos(2πft+ϕ).
    """
    # format value that starts with 0.00 to 0.00 if rounding is insignificant
    if round(amplitude, 3) == 0.00:
        return f"x(t)={amplitude:.2f}"

    signal_function = f"cos(2*pi*{frequency}*t+{phase:.2f})"
    return f"x(t)={amplitude:.2f}{signal_function}"


def main() -> None:
    """Main routine function."""
    frequency, sinusoids_list = take_sinusoids_input()
    amplitude, phase = calculate_signal(sinusoids_list)
    print(format_signal(amplitude, phase, frequency))


if __name__ == "__main__":
    main()
