
def is_valid_multiple(amount):
    """
    Checks if the amount is a multiple of RM10.
    """
    if amount % 10 == 0:
        return True
    else:
        return False
    # TODO: Implement this function
    pass

def is_balance_sufficient(amount, balance):
    """
    Checks if the balance is enough for the withdrawal.
    """
    if balance - amount >= 0:
        return True
    else:
        return False
    # TODO: Implement this function
    pass

def process_withdrawal(amount, balance):
    """
    Processes the withdrawal.
    Returns the new balance if successful.
    Returns "Invalid Amount" if not a multiple of 10.
    Returns "Insufficient Funds" if balance is too low.
    """
    if is_valid_multiple(amount) and is_balance_sufficient(amount, balance):
        return balance - amount
    elif is_valid_multiple(amount) == False:
        return "Invalid Amount"
    else:
        return "Insufficient Funds"

    # TODO: Implement this function
    pass
