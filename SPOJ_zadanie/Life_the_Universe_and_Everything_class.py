#Your program is to use the brute-force approach in order to find the Answer to Life, the Universe, and Everything.
#More precisely... rewrite small numbers from input to output.
#Stop processing input after reading in the number 42.
#All numbers at input are integers of one or two digits.

class Porównanie:
    def __init__(self, liczba:int):
        self.liczba = liczba

    def porównaj(self) -> bool:
        return self.liczba == 42

while True:
    liczba = int(input())
    obiekt = Porównanie(liczba)
    if obiekt.porównaj():
        break
    print(liczba)