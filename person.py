"""Provides the dataclass Person."""

from dataclasses import dataclass


@dataclass
class Person:
    """
    A person playing the lottery.

    Attributes
    ----------
    name : str
        the name of the person
    password : str
        the password for the login
    balance : float
        the balance of the account
    """
    name: str
    password: str
    balance: float
