from typing import Protocol

from SPOJ_zadanie.Life_the_Universe_and_Everything_SOLID.writer import Writer
from SPOJ_zadanie.Life_the_Universe_and_Everything_SOLID.checker import Checker
from SPOJ_zadanie.Life_the_Universe_and_Everything_SOLID.reader import Reader

class Service(Protocol):
    def execute(self) -> None:
        """Czytaj i wypisuj liczby aż do spełnienia warunku zatrzymania.
        Zakończ przed wypisaniem liczby, która spełnia ten warunek.

        :return: None
        """
        ...

class Services:
    def __init__(self, reader: Reader, checker: Checker, writer: Writer):
        self.reader = reader
        self.checker = checker
        self.writer = writer

    def execute(self) -> None:
         while  True:
            number = self.reader.read_number()
            if self.checker.stop(number):
                break
            self.writer.write_number(number)