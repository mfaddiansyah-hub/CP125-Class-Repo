# Lab 04 Exercise 1: Above the Class Average

def count_above_average(marks):

    if marks == []:
        return 0
    
    above_average = []

    average = sum(marks) / len(marks)

    for score in marks:

        if score > average:
            above_average.append(score)

    return len(above_average)
