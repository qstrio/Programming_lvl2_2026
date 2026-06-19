# computer vision
# author: sarah
# 15 april

from PIL import Image

import colour_helper

# load images and get information from the image

# load the kid-green image
# load the background image
# kid_image = Image.open("Data/kid-green.jpg")
# bg_image = Image.open("Data/beach.jpg")

# load the image to convert to greyscale
colour_image = Image.open("Data/beach.jpg")

# get the pixel information from the top left pixel of kid-green
# get the pixel information from the top left pixel of background image

# get the pixel information from the bottom right pixel in kid-green
# get the pixel information from the bottom right pixel in bg_image

"""
pixel = bg_image.getpixel([0, 0])
bg_pixel = bg_image.getpixel([-1, -1])
kid_pixel = kid_image.getpixel([-1, -1])

print(kid_pixel)
print(bg_pixel)
"""

"""
# top to bottom
for r in range(colour_image.height):
    # reapeat for every row
    for c in range(colour_image.width):
        pixel = colour_image.getpixel([c, r])
        print(f"Col {c}, Row {r}: {pixel}")
        # left to right
        # repeat for every volumn
        # get the pixel info
        colour_image.putpixel((c, r), colour_helper.to_greyscale(pixel))

        # if the pixel is green
        # if colour_helper.is_green(pixel):
        #     bg_pixel = bg_image.getpixel([c, r])
        #     kid_image.putpixel([c, r], bg_pixel)


colour_image.save("Data/greyscale_image.jpg")
colour_image.close()

"""

for r in range(colour_image.height):
    for c in range(colour_image.width):
        pixel = colour_image.getpixel([c, r])
        # print(f"Col {c}, Row {r}: {pixel}")
        colour_image.putpixel((c, r), colour_helper.deep_fry(pixel))

colour_image.save("Data/colour_image.jpg")
colour_image.close()
