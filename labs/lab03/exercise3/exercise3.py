# Lab 03 Exercise 3: Cinema Seat Finder

def has_adjacent_seats(seat):

    adjacent = 0
    for i in range(len(seat)-1):

        
        if seat[i]==0 and seat[i+1]==0:
            adjacent += 1

    if adjacent > 0:
        return True
    else:
        return False 
    