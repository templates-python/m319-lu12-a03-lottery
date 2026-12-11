"""Provides the dataclass Ticket."""

from dataclasses import dataclass


@dataclass
class Ticket:
    """
    A lottery ticket.

    Attributes
    ----------
    numbers : list
        the selected numbers
    joker : int
        the selected joker
    """
    numbers: list
    joker: int
