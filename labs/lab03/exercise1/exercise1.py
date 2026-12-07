# Lab 03 Exercise 1: Pixel Brightness Checker

def count_bright_spots(pixel):

    count = 0
    for i in range(len(pixel)-2):

        if len(pixel) < 3:
            break

        if (pixel[i + 1] > pixel[i] and pixel[i + 1] > pixel[i + 2]):
            count += 1

    return count 
