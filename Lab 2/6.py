"""Sobel Edge Detection"""
import numpy as np
from PIL import Image

# Constants: Sobel kernels.
H_X: np.ndarray = np.array([
    [-1, 0, 1],
    [-2, 0, 2],
    [-1, 0, 1]
])
H_Y: np.ndarray = np.array([
    [-1, -2, -1],
    [0, 0, 0],
    [1, 2, 1]
])


class GrayImage:
    """Class that represents a grayscale image."""

    def __init__(self, width: int, height: int) -> None:
        """Initialise a GrayImage instance.

        Args:
            width (int): Width of grayscale image.
            height (int): Height of grayscale image.
        """
        self.width = width
        self.height = height
        self.data = np.zeros((height, width), dtype=int)


def read_pgm(filename: str) -> GrayImage:
    """Read a PGM image file and convert it to grayscale.

    Args:
        filename (str): File name of the image.

    Returns:
        GrayImage: Converted grayscale image.
    """
    image = Image.open(filename)

    # Convert image to grayscale.
    image = image.convert('L')
    width, height = image.size
    img = GrayImage(width, height)
    img.data = np.array(image)
    return img


def write_pgm(filename: str, image: GrayImage) -> None:
    """Write a grayscale image to a PGM file.

    Args:
        filename (str): Destination of file name.
        image (GrayImage): Grayscale image.
    """
    img = Image.fromarray(image.data.astype(np.uint8))
    img.save(filename)


def convolve_image(image: GrayImage, kernel: np.ndarray) -> GrayImage:
    """Apply convolution operation to a GrayImage by using an existing kernel.

    Args:
        image (GrayImage): Grayscale image.
        kernel (np.ndarray): Convolution kernel.

    Returns:
        GrayImage: Grayscale image after convolution operation.
    """
    # Get height and width from image and kernel.
    image_h, image_w = image.data.shape
    kernel_h, kernel_w = kernel.shape

    # Define output image dimensions.
    output_h = image_h - kernel_h + 1
    output_w = image_w - kernel_w + 1
    output = GrayImage(output_w, output_h)

    # Perform convolution.
    for i in range(output_h):
        for j in range(output_w):
            # Extract region of interest.
            region = image.data[i:i+kernel_h, j:j+kernel_w]

            # Apply the transformation.
            output.data[i, j] = np.sum(region * kernel)

    return output


def sobel_edge_detection(image: GrayImage) -> GrayImage:
    """Perform sabel edge detection for a given grayscale image.

    Args:
        image (GrayImage): Grayscale image.

    Returns:
        GrayImage: Grayscale image with the edges detected.
    """
    # Create Sobel filters.
    g_x = convolve_image(image, H_X)
    g_y = convolve_image(image, H_Y)

    # Computing edge magnitude.
    edge_magnitude = np.sqrt(g_x.data**2 + g_y.data**2).astype(int)

    # Construct final image.
    output_h, output_w = g_x.data.shape
    output = GrayImage(output_w, output_h)
    output.data = edge_magnitude

    return output


def main():
    """Main function loop."""
    filename = input().strip()

    # Read input image.
    image = read_pgm(filename)

    # Process image.
    output = sobel_edge_detection(image)

    # generate output
    total = np.sum(output.data)
    print(total)
    write_pgm("output.pgm", output)


if __name__ == "__main__":
    main()
