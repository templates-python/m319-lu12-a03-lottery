"""Menu of the lottery program."""


def show_menu():
    """
    Prints the menu.
    :return: None
    """
    print('Lotto\n'
          '---------\n'
          'A) Konto Ein- und Auszahlungen tätigen\n'
          'B) Lottotipps abgeben\n'
          'Z) Beenden')


def select_menu():
    """
    Lets the user select a menu entry until the input is valid.
    :return: the selected menu entry
    """
    choice = None
    while choice is None:
        choice = input('Auswahl (A/B/Z) > ')
        if choice == '' or choice not in 'AaBbZz':
            print('Ungültige Auswahl')
            choice = None
    return choice
