"""Aliasing"""


def get_frequencies() -> tuple[int]:
    """Get signal frequency (f0) and sampling frequency (fs) from user input.

    Returns:
        tuple[int]: Signal frequency, sampling frequency.
    """
    signal, sampling = map(int, input().split())
    return signal, sampling


def get_new_frequency(f0: int, fs: int) -> int:
    """Get frequency of reconstructed sinusoid after a sinusoid after a
    sinusoid with f0 has been sampled with fs.

    Args:
        f0 (int): Signal frequency.
        fs (int): Sampling frequency.

    Returns:
        int: New frequency.
    """
    # fa = alias frequency
    fa = f0 % fs
    if fa > fs / 2:
        fa = fs - fa  # Fold it within Nyquist range
    return fa


def main() -> None:
    """Main routine function."""
    sgnl, smpling = get_frequencies()
    print(get_new_frequency(sgnl, smpling))


if __name__ == "__main__":
    main()
