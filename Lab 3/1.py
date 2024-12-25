"""Template matching using Pearson correlator"""


def read_signal() -> list[int]:
    """Read signal from user input.

    Returns:
        list[int]: Signal.
    """
    input_line = input().strip()
    signal = list(map(int, input_line.split(':')[1].strip()[1:-1].split(',')))
    return signal


def pearson_correlation(template: list[int], signal: list[int]) -> list[int]:
    """Compute Pearson correlation between a template signal and
    discrete input signal.

    Args:
        template (list[int]): The template signal filter h[n].
        signal (list[int]): The discrete input signal x[n].

    Returns:
        list[int]: List of Pearson correlation coefficients y[n]
        per valid position in the signal.
    """
    length = len(template)
    template_mean = sum(template) / length
    seq = []

    # Pearson correlation
    for i in range(len(signal) - length + 1):
        # Extract the current segment of signal.
        segment = signal[i:i + length]
        segment_mean = sum(segment) / length

        # Compute numerator
        numerator = sum((segment[k] - segment_mean) *
                        (template[k] - template_mean) for k in range(length))

        # Compute denominator
        segment_variance = sum((segment[k] - segment_mean) ** 2
                               for k in range(length))
        template_variance = sum((template[k] - template_mean) ** 2
                                for k in range(length))
        denominator = (segment_variance * template_variance) ** 0.5

        # Compute correlation and rounded to 5 digits via formatting.
        # Sidenote: I hate that Python's round() function does not enforce
        # strict decimal counts.
        correlation = "{:.5f}".format(numerator / denominator)
        seq.append(correlation)

    return seq


def print_sequence(sequence: list[float]) -> None:
    """Print a sequence of signals by the given format in the problem.

    Args:
        sequence (list[float]): Sequence of signals.
    """
    print(f"{len(sequence)}: {sequence}")


def main() -> None:
    """Main function loop."""
    h_n = read_signal()
    x_n = read_signal()
    y_n = pearson_correlation(h_n, x_n)

    print_sequence(y_n)


if __name__ == "__main__":
    main()
