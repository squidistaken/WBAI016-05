"""Frequency Response of a FIR Filter"""
import math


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


def compute_fir_response(h_n: list[int], a_x: float, omega_hat: float,
                         phi_x: float) -> tuple[float]:
    """Compute the FIR filter's frequency response.

    Args:
        h_n (list[int]): The filter's impulse response.
        a_x (float): The amplitude.
        omega_hat (float): The frequency.
        phi_x (float): The phase

    Returns:
        tuple[float]: The response's amplitude, frequency, and phase.
    """
    n = range(len(h_n))

    # Compute the sum of cosine and sine components.
    h_s = sum(h_n[_] * math.cos(omega_hat * _) for _ in n)
    h_c = sum(h_n[_] * math.sin(omega_hat * _) for _ in n)

    # Compute the amplitude of the output signal via the magnitude of the
    # complex response.
    a_y = a_x * math.sqrt(h_c**2 + h_s**2)
    omega_y = omega_hat

    # Compute the output phase, adjusting it to be within the range [-pi, pi].
    phi_y = phi_x - math.atan2(h_c, h_s)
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
    h_n = get_impulse_response()
    a_x, omega_hat, phi_x = get_input_data()
    a_y, omega_y, phi_y = compute_fir_response(h_n, a_x, omega_hat, phi_x)
    print_fir_response(a_y, omega_y, phi_y)


if __name__ == "__main__":
    main()
