"""Input validation."""
REGISTERED_BIN_IDS = [1001, 2002, 3015, 4008, 5003, 6011, 7004]
REGISTERED_EMPLOYEE_IDS = [9001, 9002]
FLOOR_TO_MAIN_BIN = {1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3, 7: 4}


def is_valid_id(text, registered):
    try:
        return int(text.strip()) in registered
    except ValueError:
        return False


def floor_of(bin_id):
    return int(str(bin_id)[0])
