"""2.3 Inverse of an FIR Filter"""
import numpy as np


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
                  os: list[int], ol: int) -> tuple[int, list]:
    """Finds the response y[n] of kernal h[n] of an FIR filter and a
    discrete input signal x[n]. The response if found by feeding the FIR
    filter the discrete signal x[n].

    Args:
        ds (list[int]): signal of the discrete input signal.
        dl (int): length of the discrete input signal.
        os (list[int]): signal of the output signal.
        ol (int): length of the output signal.

    Returns:
        tuple[int, list]: length and signal of response y[n].
    """
    # Length of filter = length output signal - length input signal + 1
    hl = ol - dl + 1
    X = []

    for idx in range(hl):
        row = [0] * idx + ds + [0] * (hl - 1 - idx)
        X.append(row)

    # We get the transpose of all rows of X here, so that for any row i in X,
    # multiplying by h and getting the sum will get you y[i].
    X = np.array(X).T

    h, _, _, _ = np.linalg.lstsq(X, np.array(os), rcond=None)
    # Reconstruct y, and if it is the same there is filter omg
    reconstructed_y = X @ h
    if np.allclose(reconstructed_y, np.array(os)):
        # Unreadable one liner that turns h into a list with ints
        return h.round().astype(int).tolist()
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
