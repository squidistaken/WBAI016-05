"""Parallel FIR Filter Frequency Response"""
import math
import cmath


def get_impulse_response() -> list[int]:
    """Get the impulse response as described in the problem examples.
    Taken from template.py

    Returns:
        list[int]: The impulse response of the FIR filter.
    """
    input_line = input().strip()
    signal = list(map(int, input_line.split(':')[1].strip()[1:-1].split(',')))
    return signal


def get_input_data():
    """Get the input data as described in the problem examples.
    Taken from template.py

    Returns:
        tuple[float]: Tuple of floats corresponding to the input data.
    """
    input_1, input_2, input_3 = map(float, input().split())
    return input_1, input_2, input_3


def compute_frequency_response(h, omega):
    n = len(h)
    response = 0
    for k in range(n):
        response += h[k] * cmath.exp(-1j * omega * n)
    return response


def compute_output_signal(h_1, h_2, a_x, omega_x, phi_x):
    response_1 = compute_frequency_response(h_1, omega_x)
    response_2 = compute_frequency_response(h_2, omega_x)
    combined = response_1 + response_2

    a_y = a_x * abs(combined)

    omega_y = omega_x

    phi_y = cmath.phase(combined)
    phi_y = (phi_y + math.pi) % (2 * math.pi) - math.pi

    return a_y, omega_y, phi_y


def main() -> None:
    """Main function loop."""
    h_1 = get_impulse_response()
    h_2 = get_impulse_response()

    a_x, omega_hat, phi_x = get_input_data()
    a_y, omega_y, phi_y = compute_output_signal(h_1, h_2, a_x, omega_hat, phi_x)
    print(a_y, omega_y, phi_y)


if __name__ == "__main__":
    main()
