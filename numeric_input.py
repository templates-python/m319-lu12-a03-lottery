"""Reads numbers from the console."""


def read_int(prompt, min_number, max_number):
    """
    Reads a whole number within a range from the console until the input is valid.
    :param prompt: the prompt to be shown
    :param min_number: the lowest allowed number
    :param max_number: the highest allowed number
    :return: the whole number
    """
    number = None
    while number is None:
        try:
            number = int(input(f'{prompt} > '))
            if not min_number <= number <= max_number:
                print(f'Gib eine Zahl von {min_number} bis {max_number} ein')
                number = None
        except ValueError:
            print('Keine gültige Zahl')
    return number


def read_float(prompt, min_number, max_number):
    """
    Reads a decimal number within a range from the console until the input is valid.
    :param prompt: the prompt to be shown
    :param min_number: the lowest allowed number
    :param max_number: the highest allowed number
    :return: the decimal number
    """
    number = None
    while number is None:
        try:
            number = float(input(f'{prompt} > '))
            if not min_number <= number <= max_number:
                print(f'Gib eine Zahl von {min_number} bis {max_number} ein')
                number = None
        except ValueError:
            print('Keine gültige Zahl')
    return number
