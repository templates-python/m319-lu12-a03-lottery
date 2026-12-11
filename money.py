"""Deposits and withdrawals of the lottery players."""

from numeric_input import read_float


def transfer_money(person):
    """
    Deposits money to or withdraws money from the account of a person until the user quits.
    :param person: the person whose balance is changed
    :return: None
    """
    choice = ' '
    while choice not in 'Zz':
        print(f'Guthaben: {person.balance}')
        choice = select_transaction()
        if choice in 'Aa':
            person.balance -= read_float('Auszahlung', 10, 20)
        elif choice in 'Ee':
            person.balance += read_float('Einzahlung', 10, 20)


def select_transaction():
    """
    Lets the user select a transaction until the input is valid.
    :return: the selected transaction (A=withdrawal, E=deposit, Z=quit)
    """
    transaction = None
    while transaction is None:
        transaction = input('Auswahl (A/E/Z) > ')
        if transaction not in ['A', 'a', 'E', 'e', 'Z', 'z']:
            transaction = None
            print('Keine gültige Auswahl')
    return transaction
