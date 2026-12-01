from SPOJ_zadanie.Life_the_Universe_and_Everything_SOLID.reader import TerminalReader
from SPOJ_zadanie.Life_the_Universe_and_Everything_SOLID.checker import CheckIfStop
from SPOJ_zadanie.Life_the_Universe_and_Everything_SOLID.writer import TerminalWriter
from SPOJ_zadanie.Life_the_Universe_and_Everything_SOLID.services import Services


class LifeTheUniverseAndEverythingApp:
    @staticmethod
    def run() -> None:
        reader = TerminalReader()
        checker = CheckIfStop(42)
        writer = TerminalWriter()

        service = Services(reader=reader, checker=checker, writer=writer)
        service.execute()