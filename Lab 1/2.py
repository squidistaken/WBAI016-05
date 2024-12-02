"""Polar coordinates to Cartesian coordinates"""
import math


def get_input_coordinates() -> tuple[float]:
    """Function that gets the input from the user.

    Returns:
        tuple of floats representing a Polar coordinate.
    """
    input_1, input_2 = map(float, input().split())
    return input_1, input_2


def convert_to_cartesian(r: float, theta: float) -> tuple[float]:
    """Calculates the Cartesian coordinate (x, y) from a
    Polar coordinate (r, theta).

    Arguments:
        r (float): r of the Polar coordinate.
        theta (float): y-coordinate of the Cartesian coordinate.

    Returns:
        tuple of floats representing r and theta.
    """
    x = math.cos(theta) * r
    y = math.sin(theta) * r
    return x, y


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
    r, t = get_input_coordinates()
    x, y = convert_to_cartesian(r, t)
    print_output_coordinates(x, y)


if __name__ == "__main__":
    main()
