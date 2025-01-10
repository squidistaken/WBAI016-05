import numpy as np
from PIL import Image

FORWARD = 1
REVERSE = -1
THRESHOLD = 0.9


class GrayImage:
    """Custom GrayImage object class."""

    def __init__(self, width: int, height: int, data: np.ndarray) -> None:
        """Initialize the GrayImage object with width, height, and data.

        Args:
            width (int): Width of the image.
            height (int): Height of the image.
            data (np.ndarray): Data of the image.
        """
        self.width = width
        self.height = height
        self.data = data


def readPGM(filename: str) -> GrayImage:
    """Reads a .pgm file and returns a GrayImage of the .pgm image.

    Args:
        filename (str): Name of the file.

    Returns:
        GrayImage: Converted GrayImage object from the original image file.
    """
    # Open the image file
    image = Image.open(filename)
    # Convert the image to grayscale
    image = image.convert('L')
    # Get the size of the image
    width, height = image.size
    # Convert the image data to a numpy array
    data = np.array(image)
    # Create a GrayImage object with the image data
    img = GrayImage(width, height, data)
    return img


def writePGM(filename: str, img: GrayImage) -> None:
    """Saves the result of the program.

    Args:
        filename (str): Name of the file.
        img (GrayImage): Result of the program's computation.
    """
    # Create an image from the GrayImage data
    image = Image.fromarray(img.data)
    # Save the image to a file
    image.save(filename)


def powerOfTwo(n: int) -> int:
    """Calculate the smallest power of two greater than or equal to n.

    Args:
        n (int): Number of which to calculate the nearest power of two for.

    Returns:
        int: The smallest power of two greater or equal to n.
    """
    return 2**np.ceil(np.log2(n))

##############################################


def fft1D(direction: int, re: np.ndarray, im: np.ndarray) -> tuple[np.ndarray]:
    """Performs a Fast Fourier Transformation in 1D.

    Args:
        direction (int): Direction of the FFT. Either 1 = FORWARD or
        -1 = REVERSE.
        re (np.ndarray): Real part of the image.
        im (np.ndarray): Imaginary part of the image.

    Returns:
        tuple[np.ndarray]: Tuple of the real and imaginary parts of the image.
    """
    # Calculate the length of the input arrays and the number of bits needed
    # to represent that length
    len_ = len(re)
    bits = int(np.log2(len_))

    # Perform the bit-reversal of the input arrays
    j = 0
    for i in range(len_-1):
        # Swap elements i and j if i is less than j
        if i < j:
            re[i], re[j] = re[j], re[i]
            im[i], im[j] = im[j], im[i]
        # Calculate the next value of j
        k = len_ >> 1
        while k <= j:
            j -= k
            k >>= 1
        j += k

    # Compute the FFT
    c1 = -1.0
    c2 = 0.0
    l2 = 1
    for _ in range(bits):
        l1 = l2
        l2 <<= 1
        u1 = 1.0
        u2 = 0.0
        # Perform the butterfly operations
        for j in range(l1):
            for i in range(j, len_, l2):
                i1 = i + l1
                # Calculate the twiddle factor
                t1 = u1 * re[i1] - u2 * im[i1]
                t2 = u1 * im[i1] + u2 * re[i1]
                # Perform the butterfly operation
                re[i1] = re[i] - t1
                im[i1] = im[i] - t2
                re[i] += t1
                im[i] += t2
            # Update the twiddle factor
            z = u1 * c1 - u2 * c2
            u2 = u1 * c2 + u2 * c1
            u1 = z
        # Update the cosine and sine values
        c2 = np.sqrt((1.0 - c1) / 2.0)
        if direction == FORWARD:
            c2 = -c2
        c1 = np.sqrt((1.0 + c1) / 2.0)

    # Scaling for reverse transform
    if direction == REVERSE:
        for i in range(len_):
            re[i] /= len_
            im[i] /= len_

    return re, im


def fft2D(direction: int, re: np.ndarray, im: np.ndarray) -> tuple[np.ndarray]:
    """Performs a Fast Fourier Transformation in 2D.

    Args:
        direction (int): Direction of the FFT. Either 1 = FORWARD or
        -1 = REVERSE.
        re (np.ndarray): Real part of the image.
        im (np.ndarray): Imaginary part of the image.

    Returns:
        tuple[np.ndarray]: Tuple of the real and imaginary parts of the image.
    """
    # 1) Get the shape of the real part of the image`
    rows, columns = re.shape
    # 2) Perform 1D FFT on each row of the real and imaginary parts of the
    # image
    for row in range(rows):
        re[row], im[row] = fft1D(direction, re[row], im[row])
    # 3) Initialize arrays to hold the real and imaginary parts of the column
    # transform
    col_re, col_im = np.zeros((columns, rows)), np.zeros((columns, rows))
    # 4) Perform 1D FFT on each column of the real and imaginary parts of the
    # image
    for column in range(columns):
        col_re[column], col_im[column] = (
            fft1D(direction, re[:, column], im[:, column])
        )

##############################################


def fftCorrelator(image: GrayImage, mask: GrayImage,
                  corrWidth: int, corrHeight: int) -> np.ndarray:
    """Finds the correlation of the FFT transformations.

    Args:
        image (GrayImage): GrayImage object of the image.
        mask (GrayImage): GrayImage object of the mask.
        corrWidth (int): Width of the correlation result.
        corrHeight (int): Height of the correlation result.

    Returns:
        np.ndarray: Correlation array.
    """
    # Calculate the width and height for the FFT, which should be a power of
    # two
    width = int(powerOfTwo(image.width + mask.width - 1))
    height = int(powerOfTwo(image.height + mask.height - 1))

    # Allocate arrays for the real and imaginary parts of the image and mask
    imreal = np.zeros((height, width))
    imimag = np.zeros((height, width))
    maskreal = np.zeros((height, width))
    maskimag = np.zeros((height, width))

    # Copy the image data into the real part of the image array
    imreal[:image.height, :image.width] = image.data

    # Copy the mirror of the mask data into the real part of the mask array
    maskreal[:mask.height, :mask.width] = mask.data[::-1, ::-1]

    # Perform FFT on the image and mask
    fft2D(FORWARD, imreal, imimag)
    fft2D(FORWARD, maskreal, maskimag)

    # Perform pairwise complex multiplication of the image and mask
    realPart = imreal * maskreal - imimag * maskimag
    imagPart = imreal * maskimag + imimag * maskreal
    imreal, imimag = realPart, imagPart

    # Perform inverse FFT on the result
    fft2D(REVERSE, imreal, imimag)

    # Copy the result into the correlation array
    corr = imreal[:corrHeight, :corrWidth]

    return corr

##############################################


def prefSum(width: int, height: int, im: np.ndarray) -> np.ndarray:
    """Computes the prefix sum for an image.

    Args:
        width (int): Width of the image.
        height (int): Height of the image.
        im (np.ndarray): Data of the image.

    Returns:
        np.ndarray: Prefix sum of the image.
    """
    # Initialize a zero matrix of the same size as the image
    ps = np.zeros((height, width), dtype=int)

    # Compute the prefix sum for the first row
    ps[0, 0] = im[0, 0]
    for c in range(1, width):
        ps[0, c] = im[0, c] + ps[0, c-1]

    # Compute the prefix sum for the remaining rows
    for r in range(1, height):
        # Compute the prefix sum for the first column
        ps[r, 0] = im[r, 0] + ps[r-1, 0]
        # Compute the prefix sum for the remaining columns
        for c in range(1, width):
            ps[r, c] = ps[r-1, c] + ps[r, c-1] - ps[r-1, c-1] + im[r, c]
    return ps


def prefSquaredSum(width: int, height: int, im: np.ndarray) -> np.ndarray:
    """Computes the prefix squared sum for an image.

    Args:
        width (int): Width of the image.
        height (int): Height of the image.
        im (np.ndarray): Data of the image.

    Returns:
        np.ndarray: Prefix squared sum of the image.
    """
    # Initialize a zero matrix of the same size as the image
    ps = np.zeros((height, width), dtype=int)

    # Compute the prefix sum of squares for the first row
    ps[0, 0] = im[0, 0]**2
    for c in range(1, width):
        ps[0, c] = im[0, c]**2 + ps[0, c-1]

    # Compute the prefix sum of squares for the remaining rows
    for r in range(1, height):
        # Compute the prefix sum of squares for the first column
        ps[r, 0] = im[r, 0]**2 + ps[r-1, 0]
        # Compute the prefix sum of squares for the remaining columns
        for c in range(1, width):
            ps[r, c] = ps[r-1, c] + ps[r, c-1] - ps[r-1, c-1] + im[r, c]**2
    return ps


def sum(row0: int, col0: int, row1: int,
        col1: int, prefsum: np.ndarray) -> int:
    """Computes the sum of the submatrix.

    Args:
        row0 (int): Row index of top-left corner of submatrix.
        col0 (int): Column index of top-left corner of submatrix.
        row1 (int): Row index of bottom-right corner of submatrix.
        col1 (int): Column index of bottom=right corner of submatrix.
        prefsum (np.ndarray): Prefix sum array.

    Returns:
        int: Computed sum of the submatrix.
    """
    # Initialize the sum
    s = 0
    # Adjust the row and column indices
    row0 -= 1
    col0 -= 1
    row1 -= 1
    col1 -= 1

    # Add and subtract elements from the prefix sum to compute the sum of
    # the submatrix
    if 0 <= row1:
        if 0 <= col1:
            s += prefsum[row1, col1]
        if 0 <= col0:
            s -= prefsum[row1, col0]
    if 0 <= row0:
        if 0 <= col1:
            s -= prefsum[row0, col1]
        if 0 <= col0:
            s += prefsum[row0, col0]

    return s

##############################################


def pearsonCorrelator(image: GrayImage, mask: GrayImage,
                      corrWidth: int, corrHeight: int) -> np.ndarray:
    """Computes the Pearson Correlation.

    Args:
        image (GrayImage): GrayImage object of the image.
        mask (GrayImage): GrayImage object of the mask.
        corrWidth (int): Width of the correlation result.
        corrHeight (int): Height of the correlation result.

    Returns:
        np.ndarray: Correlation array.
    """
    # Get the image and mask data
    im = image.data
    ms = mask.data

    # Compute standard correlation (no pearson yet!)
    corr = fftCorrelator(image, mask, corrWidth, corrHeight)

    # Compute prefix sum of image (a.k.a. summed area table)
    imprefsum = prefSum(image.width, image.height, im)
    msprefsum = prefSum(mask.width, mask.height, ms)
    imprefsqsum = prefSquaredSum(image.width, image.height, im)
    msprefsqsum = prefSquaredSum(mask.width, mask.height, ms)

    # Iterate over the correlation height
    for r in range(corrHeight):
        dr = r - mask.height + 1
        # Iterate over the correlation width
        for c in range(corrWidth):
            dc = c - mask.width + 1

            # Compute bounding box of overlap in image
            ir0 = max(dr, 0)
            ic0 = max(dc, 0)
            ir1 = min(image.height, dr+mask.height)
            ic1 = min(image.width, dc+mask.width)

            # Compute bounding box of overlap in mask
            mr0 = max(-dr, 0)
            mc0 = max(-dc, 0)
            mr1 = min(mask.height, image.height-dr)
            mc1 = min(mask.width, image.width-dc)

            # Compute number of points in overlap
            npoints = (ir1-ir0)*(ic1-ic0)

            # Compute pearson coefficient for delay (dr,dc)
            sx = sum(ir0, ic0, ir1, ic1, imprefsum)
            sx2 = sum(ir0, ic0, ir1, ic1, imprefsqsum)

            sy = sum(mr0, mc0, mr1, mc1, msprefsum)
            sy2 = sum(mr0, mc0, mr1, mc1, msprefsqsum)

            mx = sx/npoints
            my = sy/npoints

            # If the squared sum equals the product of the mean and the sum,
            # set pc to 0
            if (sx2 == mx*sx) or (sy2 == my*sy):
                pc = 0
            else:
                # Compute the denominator and the Pearson correlation
                # coefficient
                denom = np.sqrt((sx2-mx*sx)*(sy2-my*sy))
                pc = corr[r, c] - (sx/npoints)*sy
                pc /= denom

            # Update the correlation matrix
            corr[r, c] = pc

    # Return the correlation matrix
    return corr

##############################################


def drawbox(y0: int, x0: int, y1: int, x1: int, im: np.ndarray) -> int:
    """Draws a box on the image if there is a match.

    Args:
        y0 (int): y-coordinate of top-left corner.
        x0 (int): x-coordinate of top-left corner.
        y1 (int): y-coordinate of bottom-right corner.
        x1 (int): x-coordinate of bottom-right corner.
        im (np.ndarray): Data of image.

    Returns:
        int: Result of newbox, either 0 or 1. """
    # Initialize newbox as 1
    newbox = 1

    # Iterate over the range from x0 to x1
    for x in range(x0, x1):
        # If the pixel at (y0, x) or (y1, x) is white (255), set newbox to 0
        if im[y0][x] == 255 or im[y1][x] == 255:
            newbox = 0
        # Set the pixel at (y0, x) and (y1, x) to white (255)
        im[y0][x] = im[y1][x] = 255

    # Iterate over the range from y0+1 to y1-1
    for y in range(y0+1, y1-1):
        # If the pixel at (y, x0) or (y, x1) is white (255), set newbox to 0
        if im[y][x0] == 255 or im[y][x1] == 255:
            newbox = 0
        # Set the pixel at (y, x0) and (y, x1) to white (255)
        im[y][x0] = im[y][x1] = 255

    # Return newbox
    return newbox


def match(p: float, mw: int,
          mh: int, pcorr: np.ndarray, image: GrayImage) -> int:
    """Match the template in the image and count the number of matches.

    Args:
        p (float): Threshold.
        mw (int): Width of the mask.
        mh (int): Height of the mask.
        pcorr (np.ndarray): Correlation.
        image (GrayImage): Image as GrayImage object.

    Returns:
        int: Number of matches."""
    # Get the image data
    im = image.data

    # Initialize count as 0
    cnt = 0

    # Iterate over the range from mh to image height
    for r in range(mh, image.height):
        # Iterate over the range from mw to image width
        for c in range(mw, image.width):
            # If the correlation at (r, c) is greater than or equal to
            # the threshold
            if pcorr[r][c] >= THRESHOLD:
                # Increase count by the result of drawbox function
                cnt += drawbox(r-mh, c-mw, r, c, im)

    # Return count
    return cnt

##############################################


def main():
    """"Main routine."""
    # Read the input image and mask
    image = readPGM("smb_w11.pgm")
    mask = readPGM("box.pgm")

    # Calculate the dimensions of the correlation result
    corrWidth = image.width + mask.width - 1
    corrHeight = image.height + mask.height - 1

    # Perform correlation using Pearson correlator
    corr = pearsonCorrelator(image, mask, corrWidth, corrHeight)

    # Match the template in the image and count the number of matches
    cnt = match(THRESHOLD, mask.width, mask.height, corr, image)

    # Print the count of matches
    print(cnt)

    # Write the resulting image with matched boxes
    writePGM("match.pgm", image)


if __name__ == "__main__":
    main()
