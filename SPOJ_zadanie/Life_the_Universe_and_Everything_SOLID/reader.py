from typing import Protocol

class Reader(Protocol):
    def read_number(self) -> int:
        """Odczytaj jedną liczbę.

        :return: Kolejna liczba całkowita odczytana ze źródła danych.
        """
        ...

class TerminalReader:
    def read_number(self) -> int:
        number = int(input())
        return number
