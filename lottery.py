"""Creates and prints lottery tickets."""

from numeric_input import read_int
from ticket import Ticket

TICKET_PRICE = 2.00
HIGHEST_NUMBER = 42
COUNT_NUMBERS = 5
HIGHEST_JOKER = 6


def create_ticket(person):
    """
    Creates a lottery ticket if the balance of the person is sufficient.
    The price of the ticket is deducted from the balance.
    :param person: the person buying the ticket
    :return: None
    """
    if person.balance >= TICKET_PRICE:
        person.balance -= TICKET_PRICE
        ticket = Ticket([], 0)
        select_numbers(ticket)
        print_ticket(ticket)
        print(f'Guthaben: {person.balance}')
    else:
        print('Dein Guthaben reicht nicht aus')


def select_numbers(ticket):
    """
    Lets the user select the numbers and the joker for a ticket.
    A number cannot be selected twice.
    :param ticket: the ticket to fill in
    :return: None
    """
    while len(ticket.numbers) < COUNT_NUMBERS:
        number = read_int('Lottozahl', 1, HIGHEST_NUMBER)
        if number in ticket.numbers:
            print('Diese Zahl wurde schon gewählt')
        else:
            ticket.numbers.append(number)

    ticket.joker = read_int('Jokerzahl', 1, HIGHEST_JOKER)


def print_ticket(ticket):
    """
    Prints the numbers of a lottery ticket in rows of six. The selected numbers are marked with an X.
    :param ticket: the ticket to print
    :return: None
    """
    for number in range(1, HIGHEST_NUMBER + 1):
        if number in ticket.numbers:
            print(f'{"X":>4}', end='')
        else:
            print(f'{number:>4}', end='')
        if number % 6 == 0:
            print()

    print(f'Joker: {ticket.joker}')
