def check_rules(amount, location):
    if amount > 5000 and location != "Home":
        return True
    return False
