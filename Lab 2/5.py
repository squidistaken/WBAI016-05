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


def compute_frequency_response(h: list[int], omega: float) -> complex:
    """Compute the frequency response of a discrete-time FIR filter.

    Args:
        h (list[int]): Impulse response of the FIR filter.
        omega (float): Frequency to compute the response at.

    Returns:
        complex: The frequency response.
    """
    n = len(h)
    response = 0
    for k in range(n):
        # Fourier transform
        response += h[k] * cmath.exp(-1j * omega * k)
    return response


def compute_output_signal(h_1: list[int], h_2: list[int], a_x: float,
                          omega_x: float, phi_x: float) -> tuple[float]:
    """Compute the output signal of the parallel FIR filters system.

    Args:
        h_1 (list[int]): Impulse response of h_1.
        h_2 (list[int]): Impulse response of h_2.
        a_x (float): Amplitude.
        omega_x (float): Frequency.
        phi_x (float): Phase.

    Returns:
        tuple[float]: The response's amplitude, frequency, and phase.
    """
    response_1 = compute_frequency_response(h_1, omega_x)
    response_2 = compute_frequency_response(h_2, omega_x)
    combined = response_1 + response_2

    a_y = a_x * abs(combined)

    omega_y = omega_x

    phi_y = phi_x + cmath.phase(combined)

    # Normalise the phase so that is within range [-pi, pi]
    phi_y = (phi_y + math.pi) % (2 * math.pi) - math.pi

    return a_y, omega_y, phi_y


def print_fir_response(a_y: float, omega_y: float, phi_y: float) -> None:
    """Print the FIR filter's frequency response.

    Args:
        a_y (float): Response's ampltitude.
        omega_y (float): Response's frequency.
        phi_y (float): Response's phase.
    """
    a_y_str = f"{a_y:.2f}"
    omega_y_str = f"{omega_y:.2f}"
    phi_y_str = f"{phi_y:.2f}"

    if a_y_str == "0.00":
        print("y[n]=0.00")
    else:
        sign = "+" if phi_y >= 0 else ""
        print(f"y[n]={a_y_str}cos({omega_y_str}*n{sign}{phi_y_str})")


def main() -> None:
    """Main function loop."""
    h_1 = get_impulse_response()
    h_2 = get_impulse_response()
    a_x, omega_hat, phi_x = get_input_data()
    a_y, omega_y, phi_y = compute_output_signal(h_1, h_2, a_x, omega_hat,
                                                phi_x)
    print_fir_response(a_y, omega_y, phi_y)


if __name__ == "__main__":
    main()
