"""2.1 FIR Filter"""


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


def find_response(fs: list[int], fl: int,
                  ds: list[int], dl: int) -> tuple[int, list]:
    """Finds the response y[n] of kernal h[n] of an FIR filter and a
    discrete input signal x[n]. The response if found by feeding the FIR
    filter the discrete signal x[n].

    Args:
        fs (list[int]): signal of the FIR filter.
        fl (int): length of the FIR filter.
        ds (list[int]): signal of the discrete input signal.
        dl (int): length of the discrete input signal.

    Returns:
        tuple[int, list]: length and signal of response y[n].
    """
    # Find the windows of h[n] and x[n] for all n (e.g. n = 0, h[0]*x[n-0]).
    response_list = []
    for n in range(fl):
        # Set response to [0] * n, so we extend the window for easier addition
        # as the lists will have the same size.
        response = [0] * n
        for idx in range(dl):
            response += [fs[n] * ds[idx]]
        # Add extra zeros to the end of the list, so that the lists will be
        # the same size.
        response += [0] * (fl - 1 - n)
        response_list.append(response)

    # Calculate proper response y[n].
    # Response y[n] is set to a list of length (len(fs) + len(ds) - 1) here.
    y_n = [0] * (fl + dl - 1)
    for response in response_list:
        for idx in range((fl + dl - 1)):
            y_n[idx] += response[idx]

    return len(y_n), y_n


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
    fir_signal, fir_length = read_signal()
    discrete_signal, discrete_length = read_signal()
    r_length, r_signal = find_response(
        fir_signal, fir_length, discrete_signal, discrete_length
    )
    print_signal(r_length, r_signal)


if __name__ == "__main__":
    main()
