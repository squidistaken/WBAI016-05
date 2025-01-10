"""z-domain to time domain"""
import cmath


def read_input() -> tuple[int, list[float]]:
    """Takes the input as described in the problem description.

    Returns:
        tuple[int, list[float]]: The amount of roots (M) and
        all angles of the roots phi_k.
    """
    M = int(input())
    if M == 1:
        roots = [float(input())]
    else:
        given_string = input().split(" ")
        # This if statement is needed, since some inputs on Themis
        # start with an empty space. If this if-clause was not here,
        # the code would result in a runtime error.
        if given_string[0] == "":
            given_string = given_string[1:]
        roots = list(map(float, given_string))

    return M, roots


def poly_multiplication(poly_1: list[float | complex],
                        poly_2: list[float | complex]
                        ) -> list[float | complex]:
    """Performs the multiplication of two polynomials.

    Args:
        poly_1 (list[float | complex]): List that represents a polynomial.
        poly_2 (list[float | complex]): List that represents a polynomial.

    Returns:
        list[float | complex]: The result of the multiplication of the two
        polynomials.
    """
    length = len(poly_1) + len(poly_2) - 1
    result = [0] * length
    for idx_1, coeff_1 in enumerate(poly_1):
        for idx_2, coeff_2 in enumerate(poly_2):
            result[idx_1 + idx_2] += coeff_1 * coeff_2
    return result


def z_domain_to_impulse(angles: list[float]) -> list[float | complex]:
    """Gets the corresponding time-domain impulse response
    function h[n] from the roots or zeros of the FIR system X(z).

    Args:
        angles (list[float]): Roots z_k defined as angles.

    Returns:
        list[float | complex]: List of the complex impulse response function.
    """
    # Get roots as z_k = e^j*phi_k.
    roots = [cmath.exp(1j * phi) for phi in angles]

    # X(z) is defined as a multiplication of the term (1-z_k*z^-1). The first
    # term z_0 is 1.00, after that perform multiplication for every root.
    x_z = [1.00]
    for root in roots:
        x_z = poly_multiplication(x_z, [1, -root])
    return x_z


def print_impulse_response(impulse_response: list[float | complex]) -> None:
    """Prints the impulse response in the correct format.

    Args:
        impulse (list[float | complex]): List of floats and complex numbers
        resembling the impulse response function h[n].
    """
    h_n = [round(impulse.real, 3) for impulse in impulse_response]
    print(f"{len(h_n)}: [{','.join(f'{x:.2f}' for x in h_n)}]")


def main() -> None:
    """Main function loop."""
    M, root_angles = read_input()
    impulse_response = z_domain_to_impulse(root_angles)
    print_impulse_response(impulse_response)


if __name__ == "__main__":
    main()
