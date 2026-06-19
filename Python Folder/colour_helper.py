# colour helper
# April 17
# Sarah wang


def is_green(pixel: tuple[int, int, int]) -> bool:
    """params:
    pixel: list of red, green, blue values"""

    red, green, blue = pixel
    return (
        green > 100
        and red < 150
        and blue < 150
        or green > 200
        and red < 240
        and blue < 240
    )


def to_greyscale(pixel: tuple[int, int, int]) -> tuple[int, int, int]:
    """converts given pixel to grayscale using aveage.
    params:
        pixel - r, g, b, subpixels
    returns:
        a grayscale version of the coloured pixel"""

    r, g, b = pixel
    avg_val = (r + g + b) // 3
    return (avg_val, avg_val, avg_val)


def colour(pixel: tuple[int, int, int]) -> str:
    r, g, b = pixel
    if r > 230 and g < 25 and b < 25:
        return "red"
    elif r > 230 and g < 25 and b > 230:
        return "magenta"
    elif r > 230 and g > 230 and b > 230:
        return "white"
    elif g > 230 and r < 25 and b < 25:
        return "green"
    elif g > 230 and r > 230 and b < 25:
        return "yellow"
    elif b > 230 and r < 25 and g < 25:
        return "blue"
    elif r < 25 and g < 25 and b < 25:
        return "black"
    else:
        return ""


def deep_fry(pixel: tuple[int, int, int]) -> tuple:
    """experimental: setting each pixel to an extreme value. i really don't know what i'm doing here"""
    r, g, b = pixel
    if r > g and r > b:
        return (255, 0, 0)
    elif abs(r - b) < 25:
        return (255, 0, 255)
    elif (r + g + b) / 3 > 230:
        return (255, 255, 255)
    elif g > b and g > r:
        return (0, 255, 0)
    elif abs(g - r) < 30:
        return (255, 255, 0)
    elif b > r and b > g:
        return (0, 0, 255)
    elif (r + g + b) / 3 < 30:
        return (0, 0, 0)
    else:
        return to_greyscale(pixel)


if __name__ == "__main__":
    pixels = [
        (255, 0, 0),
        (0, 255, 0),
        (0, 0, 255),
        (0, 0, 0),
        (255, 255, 0),
        (255, 0, 255),
        (0, 255, 255),
        (49, 201, 49),
        (50, 201, 50),
        (231, 24, 24),
    ]

    # for pixel in pixels:
    #     if is_green(pixel):
    #         print("The pixel is green!")
    #     else:
    #         print("The pixel is not green.")

    for pixel in pixels:
        print(colour(pixel))

    pixel = (255, 77, 128)
    print(colour(pixel))
