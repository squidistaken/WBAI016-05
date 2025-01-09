"""z-domain to time domain"""
import cmath


def read_input() -> tuple[int, list[float]]:
    """Takes the input as described in the problem description.

    Returns:
        tuple[int, list[int]]
    """
    # Number M of complex-valued roots of the system function X(z)
    M = int(input())
    if M == 1:
        roots = [float(input())]
    else:
        given_string = input().split(" ")
        # weird workaround because the input has an empty space at the front LOL
        if given_string[0] == "":
            given_string = given_string[1:]
        roots = list(map(float, given_string))

    return M, roots


def z_domain_to_impulse(M: int, angles: list[float]):
    # Get zeros as z_k = e^j*phi_k.
    zeros = [cmath.exp(1j * phi) for phi in angles]
    # Given these zeros z_k, we can write the system X(z) as (1 - z_k z^-1) for k = 0, ..., M
    # After that, use some calculation to go from system X(z) to the impulse response function
    # h[n] for the system. 
    # TODO: find the calculation that is used to go from X(z) to impulse respose function h[n].

    # Create X(z) as a polynomial.
    def multiplication(part_1, part_2):
        """Multiplication of two polynomials."""
        length = len(part_1) + len(part_2) - 1
        res = [0] * length
        for o1, i1 in enumerate(part_1):
            for o2, i2 in enumerate(part_2):
                res[o1 + o2] += i1 * i2

        return res

    # First term will be 1 - z_1 z^-1
    x_z = [1.00]
    for zero in zeros:
        x_z = multiplication(x_z, [1, -zero])
    return x_z


def print_impulse_response(impulse_response: list[complex]) -> None:
    """Prints the given impulse response in the correct format.

    Args:
        impulse (list[complex]): List of complex numbers.
    """
    # Convert all elements of the impulse response to real-valued numbers
    # and round them to 2 digits after decimal point
    h_n = [round(impulse.real, 3) for impulse in impulse_response]
    print(f"{len(h_n)}: [{','.join(f'{x:.2f}' for x in h_n)}]")


def main() -> None:
    """Main function loop."""
    M, root_angles = read_input()
    impulse_response = z_domain_to_impulse(M, root_angles)
    print_impulse_response(impulse_response)


if __name__ == "__main__":
    main()
