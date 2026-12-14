# Lab 04 Exercise 2: Judges' Final Score

def calculate_final_score(scores):

    if len(scores) < 3:
        return 0

    remaining_score = len(scores) - 2
    final_score = (sum(scores) - min(scores) - max(scores)) / remaining_score

    return final_score