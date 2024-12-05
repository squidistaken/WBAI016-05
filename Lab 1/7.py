"""Multipath fading"""
import math

SPEED_OF_LIGHT: int = 3e8
FREQUENCY: int = 150e6


def get_coordinates() -> tuple[int]:
    """Get coordinates from user input.

    Returns:
        tuple[int]: dr, dx, x
    """
    dr, dt, x = map(int, input().split())
    return (dr, dt, x)


def multipath_fading(dr: int, dt: int, x: int) -> float:
    """Calculate amplitude of a received signal via multipath fading.

    Args:
        dr (int): x coordinate of reflector.
        dt (int): y coordinate of reflector.
        x (int): x coordinate of receiver.

    Returns:
        float: Amplitude.
    """
    # Time delay from original signal.
    t1 = x / SPEED_OF_LIGHT

    # Distances
    d1 = math.sqrt(dr**2 + dt**2)
    d2 = math.sqrt((x - dr)**2 + dt**2)

    # Time delay from reflected signal.
    t2 = (d1 + d2) / SPEED_OF_LIGHT

    # Identity for sum of cosines.
    amplitude = abs(2 * math.cos(math.pi * FREQUENCY * (t2 - t1)))

    return amplitude


def print_amplitude(n: int) -> None:
    """Print the given amplitude.

    Args:
        n (int): Number representing amplitude.
    """
    print("{:.2f}".format(n))


def main() -> None:
    """Main routine function."""
    coords = get_coordinates()
    amplitude = multipath_fading(coords[0], coords[1], coords[2])
    print_amplitude(amplitude)


if __name__ == "__main__":
    main()
