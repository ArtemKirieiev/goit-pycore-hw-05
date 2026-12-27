"""Homework 5, task 4: assistant bot with decorator-based error handling."""

from collections.abc import Callable
from functools import wraps


def input_error(func: Callable[..., str]) -> Callable[..., str]:
    """
    Decorate a command handler to turn input errors into messages.

    Parameters
    ----------
    func : Callable[..., str]
        Command handler that returns a message for the user.

    Returns
    -------
    Callable[..., str]
        Wrapped handler. It returns an error message instead of raising
        ValueError, KeyError or IndexError, so the bot keeps running.
    """
    # wraps keeps the name and docstring of the original function
    @wraps(func)
    def inner(*args, **kwargs) -> str:
        try:
            return func(*args, **kwargs)
        except ValueError:
            # 'name, phone = args' got a wrong number of arguments
            return "Give me name and phone please."
        except KeyError:
            # No such name in the phone book
            return "Contact not found."
        except IndexError:
            # 'args[0]' on an empty list
            return "Enter user name."

    return inner


def parse_input(user_input: str) -> tuple[str, list[str]]:
    """
    Split user input into a command and its arguments.

    The command is converted to lower case, so 'ADD', 'Add' and 'add'
    are treated the same. Arguments keep their original case.

    Parameters
    ----------
    user_input : str
        Raw line entered by the user.

    Returns
    -------
    tuple[str, list[str]]
        Command in lower case and the list of its arguments.
        ``("", [])`` if the input is empty or contains only spaces.
    """
    words = user_input.split()
    # Empty input: 'cmd, *args = []' would raise ValueError
    if not words:
        return "", []

    # First word is the command, the rest go to the args list
    cmd, *args = words
    return cmd.lower(), args


@input_error
def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    """
    Add a new contact or overwrite the phone of an existing one.

    Parameters
    ----------
    args : list[str]
        Contact name and phone number.
    contacts : dict[str, str]
        Phone book: name -> phone number. Modified in place.

    Returns
    -------
    str
        Status message.
    """
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    """
    Change the phone number of an existing contact.

    Parameters
    ----------
    args : list[str]
        Contact name and new phone number.
    contacts : dict[str, str]
        Phone book: name -> phone number. Modified in place.

    Returns
    -------
    str
        Status message.
    """
    name, phone = args
    # Assignment to a missing key creates it instead of raising KeyError,
    # so the error must be raised explicitly
    if name not in contacts:
        raise KeyError(name)

    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    """
    Get the phone number of a contact.

    Parameters
    ----------
    args : list[str]
        Contact name.
    contacts : dict[str, str]
        Phone book: name -> phone number.

    Returns
    -------
    str
        Phone number of the contact.
    """
    name = args[0]
    return contacts[name]


@input_error
def show_all(contacts: dict[str, str]) -> str:
    """
    Format all saved contacts as text, one 'name: phone' per line.

    Parameters
    ----------
    contacts : dict[str, str]
        Phone book: name -> phone number.

    Returns
    -------
    str
        All contacts, or a message if the phone book is empty.
    """
    if not contacts:
        return "No contacts saved yet."

    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main() -> None:
    """Run the request-response loop of the assistant bot."""
    contacts: dict[str, str] = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        match command:
            case "":
                # Empty input: just ask again
                continue
            case "close" | "exit":
                print("Good bye!")
                break
            case "hello":
                print("How can I help you?")
            case "add":
                print(add_contact(args, contacts))
            case "change":
                print(change_contact(args, contacts))
            case "phone":
                print(show_phone(args, contacts))
            case "all":
                print(show_all(contacts))
            case _:
                print("Invalid command.")


if __name__ == "__main__":
    main()