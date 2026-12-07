# Lab 03 Exercise 4: Weather Trend Analyzer

def has_warming_trend(days):

    warning = 0
    for i in range (len(days)-2):

        if days[i] < days[i+1] and days[i+1] < days[i+2]:
            warning += 1

    if warning > 0:
        return True
    else:
        return False