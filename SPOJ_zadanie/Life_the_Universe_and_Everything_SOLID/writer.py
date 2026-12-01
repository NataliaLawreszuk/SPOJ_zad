from typing import Protocol

class Writer(Protocol):
    def write_number(self, liczba: int) -> None:
        """Przekaż liczbę na wyjście

        :param liczba: Liczba całkowita wysłana do drukowania
        :return: None
        """
        ...


class TerminalWriter:
    def write_number(self, liczba: int) -> None:
        print(liczba)