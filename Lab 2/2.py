"""2.2 Cascading FIRs"""


def read_cascade() -> list[tuple[list, int]]:
    """Reads the cascade of k FIR filters as seen in the problem's example
    and returns a list of all filter kernels.

    Returns:
        list[tuple[list, int]]: list of tuples resembling the signal
        and length of a FIR filter kernel.
    """
    # Take k FIR filters
    k_fir = int(input())

    # Take k filter kernels h1, h2, ..., hk.
    filter_kernels = []
    for idx in range(k_fir):
        fir_signal, fir_len = read_signal()
        filter_kernels.append((fir_signal, fir_len))

    return filter_kernels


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


def calculate_cascading_firs(firs: list[tuple[list, int]],
                             ds: list[int], dl: int) -> tuple[int, list]:
    """Calculates the output of FIR filter i in the cascade and
    passes that output to filter i + 1. It does this for all
    filters in the cascade and returns response y[n].

    Args:
        firs (list[tuple[list, int]): list of all FIR filters
        represented by a tuple of their signal (list) and length (int).
        ds (list[int]): signal of the discrete input signal.
        dl (int): length of the discrete input signal.

    Returns:
        tuple[int, list]: length and signal of response y[n] of all filters.
    """
    # Begin with first filter and original input signal and calculate y[n].
    # Then, set y[n] as the input filter and use this to find the
    # response of the next filter.
    for fir in firs:
        signal, length = fir[0], fir[1]
        dl, ds = find_response(signal, length, ds, dl)

    return dl, ds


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
    fir_kernels = read_cascade()
    discrete_signal, discrete_length = read_signal()
    response_length, response_signal = calculate_cascading_firs(
        fir_kernels, discrete_signal, discrete_length
        )
    print_signal(response_length, response_signal)


if __name__ == "__main__":
    main()
