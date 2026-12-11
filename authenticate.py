"""Authentication of the lottery players."""

from person import Person


def login():
    """
    Asks for a password and searches the matching person.
    :return: the person with this password or None if no person matches
    """
    # TODO: implement the function


def load_people():
    """
    Loads the list of all players.
    :return: list of Person-objects
    """
    people_list = []
    people_list.append(Person('Inga', 'geheim', 14.00))
    people_list.append(Person('Peter', 'secrät', 7.00))
    people_list.append(Person('Beatrice', 'passWORT', 23.00))
    return people_list
