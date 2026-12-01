from typing import Protocol

class Checker(Protocol):
    def stop(self, liczba:int) -> bool:
        """Sprawdź czy przetwarzanie ma się zakończyć

        :param liczba: Wczytana liczba całkowita
        :return: True jeżeli należy zakończyć pętlę przed wypisaniem liczby
                 False jeżeli należy wypisać liczbę i kontynuować
        """
        ...


class CheckIfStop:
    def __init__(self, stop_value:int):
        self.stop_value = stop_value

    def stop(self, liczba:int) -> bool:
        return liczba == self.stop_value