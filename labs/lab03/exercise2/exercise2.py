# Lab 03 Exercise 2: Subway Station Hop Counter

def find_station(station, name):

    for i in range(len(station)):

        if station[i] == name:
            return i
        
    return -1


def count_stops(station, start, end):

    if find_station(station,end) == -1 or find_station(station,start) == -1:
        return -1

    if find_station(station,start) >= find_station(station,end):
        return (find_station(station,start) - find_station(station,end))
    
    elif find_station(station,end) >= find_station(station,start):
        return (find_station(station,end) - find_station(station,start))
    