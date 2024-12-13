"""2.3 Inverse of an FIR Filter"""


def read_signal() -> tuple[list, int]:
    """Read the input signal as described in the problem examples.
    Taken from template.py

    Returns:
        tuple[list, int]: tuple of signal and length of signal.
    """
    input_line = input().strip()
    length = int(input_line.split(':')[0])
    signal = list(map(int, input_line.split(':')[1].strip()[1:-1].split(',')))
    return signal, length


def find_response(ds: list[int], dl: int,
                  os: list[int], ol: int) -> tuple[int, list] | str:
    """Finds the response y[n] of kernal h[n] of an FIR filter and a
    discrete input signal x[n]. The response if found by feeding the FIR
    filter the discrete signal x[n].

    Args:
        ds (list[int]): signal of the discrete input signal.
        dl (int): length of the discrete input signal.
        os (list[int]): signal of the output signal.
        ol (int): length of the output signal.

    Returns:
        tuple[int, list] | str: length and signal of response y[n]
        or NO FIR if there is no FIR filter.
    """
    # Length of filter = length output signal - length input signal + 1
    hl = ol - dl + 1
    X = []

    # Create a M x M matrix of X, where M is len(os)
    for idx in range(hl):
        row = [0] * idx + ds + [0] * (hl - 1 - idx)
        X.append(row)

    X.append([0] * len(X[0]))
    # Create the transpose of matrix X, so that X * h = y
    X_t = [[X[j][i] for j in range(len(X))] for i in range(len(X[0]))]
    h = [0] * len(X_t)

    for i in range(len(X_t)):
        # Break early, so that h[i] /= X_t[i][i] doesn't divide by zero.
        if i == hl:
            break
        h[i] = os[i]
        # Calculate h for every column of X
        for j in range(i):
            h[i] -= X_t[i][j] * h[j]
        h[i] /= X_t[i][i]

    # Reconstruct y with the calculated signal h.
    reconstructed_y = []
    for i in range(len(X_t)):
        y_i = 0
        for j in range(len(X_t[i])):
            y_i += X_t[i][j] * h[j]
        reconstructed_y.append(y_i)

    # If the reconstructed signal y and the output signal y are the same,
    # return h, else return that there is no FIR.
    if reconstructed_y == os:
        reconstructed_h = []
        for i in range(hl):
            reconstructed_h.append(int(h[i]))
        return reconstructed_h
    else:
        return "NO FIR"


def print_signal(length: int, signal: list[int]) -> None:
    """Formats and prints a signal given in arguments.
    Taken and modified from template.py.

    Args:
        length (int): length of the given signal.
        signal (list[int]): signal of the given signal.
    """
    print(f"{length}: {signal}")


def main() -> None:
    """Main function loop."""
    discrete_signal, discrete_length = read_signal()
    output_signal, output_length = read_signal()
    output = find_response(
        discrete_signal, discrete_length, output_signal, output_length
    )
    if isinstance(output, list):
        print_signal(len(output), output)
    elif isinstance(output, str):
        print(output)


if __name__ == "__main__":
    main()
