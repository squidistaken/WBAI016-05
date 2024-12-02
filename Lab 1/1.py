"""Cartesian coordinates to Polar coordinates"""
import math


def get_input_coordinates() -> tuple[int]:
    """Function that gets the input from the user.

    Returns:
        tuple of ints representing a Cartesian coordinate.
    """
    input_1, input_2 = map(int, input().split())
    return input_1, input_2


def convert_to_polar(x: int, y: int) -> tuple[float]:
    """Calculates the Polar cordinate (r, theta) from a
    Cartesian coordinate (x, y).

    Arguments:
        x (int): x-coordinate of the Cartesian coordinate.
        y (int): y-coordinate of the Cartesian coordinate.

    Returns:
        tuple of floats representing r and theta.
    """
    r = math.sqrt(x**2 + y**2)
    theta = math.atan2(y, x)
    return r, theta


def print_output_coordinates(left_value: float, right_value: float) -> None:
    """Formats and prints the given arguments as coordinates.

    Arguments:
        left_value (float): the value on the left side of the coordinate.
        right_value (float): the value on the right side of the coordinate.

    Returns:
        None
    """
    print(f"{left_value:.2f} {right_value:.2f}")


def main() -> None:
    """Main routine function."""
    x, y = get_input_coordinates()
    r, t = convert_to_polar(x, y)
    print_output_coordinates(r, t)


if __name__ == "__main__":
    main()
