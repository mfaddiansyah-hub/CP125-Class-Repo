# Lab 04 Exercise 3: Tanks to Refill

def get_tanks_to_refill(tank_level, capacity):

    refuel = []
    below_quarter = capacity / 4

    for i in range(len(tank_level)):

        if tank_level[i] < below_quarter:
            refuel.append(i)

    return refuel