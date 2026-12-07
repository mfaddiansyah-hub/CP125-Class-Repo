# Lab 03 Exercise 5: Race Overtake Detector

def find_position(checkpoint, car):

    for i in range(len(checkpoint)):

        if checkpoint[i] == car:
            return i


def did_overtake(check1,check2,car1,car2):

    if find_position(check1,car1) < find_position(check1,car2) and find_position(check2,car1) > find_position(check2,car2):
        return True
    else:
        return False