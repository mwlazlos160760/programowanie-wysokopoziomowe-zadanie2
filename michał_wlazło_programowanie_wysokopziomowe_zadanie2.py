# Michal Wlazlo s160760 Programowanie obiektowe Zadanie 2


# klasa reprezentujaca ksiazke
class Book:

    def __init__(self, tytul, autor, sztuki):
        self.tytul = tytul
        self.autor = autor
        self._sztuki = sztuki  # podkreslnik bo nie chcemy zeby ktos zmienial to z zewnatrz

    # zmniejsza liczbe dostepnych egzemplarzy o 1
    def wypozycz(self):
        if self._sztuki > 0:
            self._sztuki -= 1
            return True
        return False

    # oddanie ksiazki - dodajemy egzemplarz z powrotem
    def zwroc(self):
        self._sztuki += 1

    # getter do sprawdzenia ile jest na stanie
    def ile_dostepnych(self):
        return self._sztuki

    # zeby print() ladnie wyswietlal ksiazke
    def __str__(self):
        return f'"{self.tytul}" - {self.autor} (dostepne: {self._sztuki})'


# bazowa klasa uzytkownika - Reader i Librarian beda po niej dziedziczyc
class User:

    def __init__(self, login, haslo, rola):
        self.login = login
        self._haslo = haslo  # z podkreslnikiem zeby nie bylo widoczne na zewnatrz
        self.rola = rola

    # porownuje haslo
    def sprawdz_haslo(self, haslo):
        return self._haslo == haslo

    def __str__(self):
        return f"{self.rola}: {self.login}"


# czytelnik - dziedziczy z User
class Reader(User):

    def __init__(self, login, haslo):
        super().__init__(login, haslo, "czytelnik")
        self.wypozyczone = []  # lista wypozyczonych ksiazek
        self.prosby = []  # lista prosb o przedluzenie

    # polimorfizm - kazda rola ma swoje menu
    def menu(self):
        print(f"\nMENU CZYTELNIKA ({self.login})")
        print("1. Przegladaj katalog")
        print("2. Wypozycz ksiazke")
        print("3. Zwroc ksiazke")
        print("4. Moje wypozyczenia")
        print("5. Prosba o przedluzenie")
        print("0. Wyloguj")


# bibliotekarz - tez dziedziczy z User
class Librarian(User):

    def __init__(self, login, haslo):
        super().__init__(login, haslo, "bibliotekarz")

    # inne menu niz czytelnik
    def menu(self):
        print(f"\nMENU BIBLIOTEKARZA ({self.login})")
        print("1. Przegladaj katalog")
        print("2. Lista wypozyczen")
        print("3. Obsluga prosb o przedluzenie")
        print("0. Wyloguj")


# glowna klasa - laczy ksiazki i uzytkownikow
class Library:

    def __init__(self):
        self._ksiazki = []
        self._uzytkownicy = []

    def dodaj_ksiazke(self, ksiazka):
        self._ksiazki.append(ksiazka)

    def dodaj_uzytkownika(self, uzytkownik):
        self._uzytkownicy.append(uzytkownik)

    def pobierz_ksiazki(self):
        return self._ksiazki

    # szuka uzytkownika po loginie i sprawdza haslo
    def zaloguj(self, login, haslo):
        for u in self._uzytkownicy:
            if u.login == login and u.sprawdz_haslo(haslo):
                return u
        return None

    # wypozyczanie ksiazki
    def wypozycz(self, czytelnik, ksiazka):
        if ksiazka in czytelnik.wypozyczone:
            print("Masz juz ta ksiazke.")
            return
        if ksiazka.wypozycz():
            czytelnik.wypozyczone.append(ksiazka)
            print(f'Wypozyczono: "{ksiazka.tytul}"')
        else:
            print(f'Brak egzemplarzy: "{ksiazka.tytul}"')

    # zwracanie ksiazki
    def zwroc(self, czytelnik, ksiazka):
        if ksiazka not in czytelnik.wypozyczone:
            print("Nie masz tej ksiazki.")
            return
        ksiazka.zwroc()
        czytelnik.wypozyczone.remove(ksiazka)
        # jesli byla prosba o przedluzenie to ja kasujemy
        if ksiazka in czytelnik.prosby:
            czytelnik.prosby.remove(ksiazka)
        print(f'Zwrocono: "{ksiazka.tytul}"')

    # wysylanie prosby o przedluzenie
    def wysylaj_prosbe(self, czytelnik, ksiazka):
        if ksiazka not in czytelnik.wypozyczone:
            print("Nie masz tej ksiazki.")
            return
        if ksiazka in czytelnik.prosby:
            print("Prosba juz wyslana.")
            return
        czytelnik.prosby.append(ksiazka)
        print(f'Wyslano prosbe o przedluzenie: "{ksiazka.tytul}"')

    # lista wszystkich wypozyczen - dla bibliotekarza
    def wszystkie_wypozyczenia(self):
        wynik = []
        for u in self._uzytkownicy:
            if isinstance(u, Reader):
                for k in u.wypozyczone:
                    wynik.append((u, k))
        return wynik

    # lista prosb o przedluzenie - tez dla bibliotekarza
    def wszystkie_prosby(self):
        wynik = []
        for u in self._uzytkownicy:
            if isinstance(u, Reader):
                for k in u.prosby:
                    wynik.append((u, k))
        return wynik

    # akceptacja prosby
    def akceptuj_prosbe(self, czytelnik, ksiazka):
        czytelnik.prosby.remove(ksiazka)
        print(f'Zaakceptowano przedluzenie: "{ksiazka.tytul}" dla {czytelnik.login}')

    # odrzucenie prosby
    def odrzuc_prosbe(self, czytelnik, ksiazka):
        czytelnik.prosby.remove(ksiazka)
        print(f'Odrzucono przedluzenie: "{ksiazka.tytul}" dla {czytelnik.login}')


# dane poczatkowe - te same co w zadaniu 1
def stworz_dane():
    lib = Library()

    # ksiazki
    lib.dodaj_ksiazke(Book("Wiedzmin", "Andrzej Sapkowski", 3))
    lib.dodaj_ksiazke(Book("Pan Tadeusz", "Adam Mickiewicz", 2))
    lib.dodaj_ksiazke(Book("Hobbit", "J.R.R. Tolkien", 10))
    lib.dodaj_ksiazke(Book("Lsnienie", "Stephen King", 4))
    lib.dodaj_ksiazke(Book("Dzieci z Bullerbyn", "Astrid Lindgren", 5))

    # uzytkownicy + konto bibliotekarza
    lib.dodaj_uzytkownika(Reader("Michal", "tajne123"))
    lib.dodaj_uzytkownika(Reader("Maciej", "tajne456"))
    lib.dodaj_uzytkownika(Reader("Magda", "tajne789"))
    lib.dodaj_uzytkownika(Librarian("admin", "admin"))

    return lib


# wypisuje ksiazki z numeracją
def pokaz_ksiazki(lista):
    if not lista:
        print("Brak ksiazek.")
        return
    for i, k in enumerate(lista, 1):
        print(f"  {i}. {k}")  # uzywa __str__


# wybor ksiazki po numerze z listy
def wybierz_ksiazke(lista):
    pokaz_ksiazki(lista)
    try:
        nr = int(input("Podaj numer (0 to anuluj): "))
        if 1 <= nr <= len(lista):
            return lista[nr - 1]
    except ValueError:
        print("Podaj liczbe.")
    return None


# petla menu czytelnika
def obsluz_czytelnika(lib, reader):
    while True:
        reader.menu()
        wybor = input("Wybierz: ").strip()

        if wybor == "1":
            print("\nKATALOG")
            pokaz_ksiazki(lib.pobierz_ksiazki())

        elif wybor == "2":
            print("\nDOSTEPNE KSIAZKI")
            dostepne = [k for k in lib.pobierz_ksiazki() if k.ile_dostepnych() > 0]
            ksiazka = wybierz_ksiazke(dostepne)
            if ksiazka:
                lib.wypozycz(reader, ksiazka)

        elif wybor == "3":
            if not reader.wypozyczone:
                print("Nie masz wypozyczonych ksiazek.")
                continue
            print("\nTWOJE KSIAZKI")
            ksiazka = wybierz_ksiazke(list(reader.wypozyczone))
            if ksiazka:
                lib.zwroc(reader, ksiazka)

        elif wybor == "4":
            if not reader.wypozyczone:
                print("Nie masz wypozyczonych ksiazek.")
            else:
                print("\nMOJE WYPOZYCZENIA")
                for i, k in enumerate(reader.wypozyczone, 1):
                    info = " [prosba wyslana]" if k in reader.prosby else ""
                    print(f"  {i}. {k.tytul} - {k.autor}{info}")

        elif wybor == "5":
            if not reader.wypozyczone:
                print("Nie masz wypozyczonych ksiazek.")
                continue
            do_prosb = [k for k in reader.wypozyczone if k not in reader.prosby]
            if not do_prosb:
                print("Juz wyslales prosby dla wszystkich ksiazek.")
                continue
            print("\nWYBIERZ KSIAZKE")
            ksiazka = wybierz_ksiazke(do_prosb)
            if ksiazka:
                lib.wysylaj_prosbe(reader, ksiazka)

        elif wybor == "0":
            print("Wylogowano.")
            break

        else:
            print("Zly wybor, sprobuj ponownie.")


# petla menu bibliotekarza
def obsluz_bibliotekarza(lib, librarian):
    while True:
        librarian.menu()
        wybor = input("Wybierz: ").strip()

        if wybor == "1":
            print("\nKATALOG")
            pokaz_ksiazki(lib.pobierz_ksiazki())

        elif wybor == "2":
            # kto co wypozyczyl
            wypozyczenia = lib.wszystkie_wypozyczenia()
            if not wypozyczenia:
                print("Nikt nic nie wypozyczyl.")
            else:
                print("\nWYPOZYCZENIA")
                for i, (czytelnik, ksiazka) in enumerate(wypozyczenia, 1):
                    print(f"  {i}. {ksiazka.tytul} - {ksiazka.autor} -> {czytelnik.login}")

        elif wybor == "3":
            # prosby o przedluzenie
            prosby = lib.wszystkie_prosby()
            if not prosby:
                print("Brak prosb o przedluzenie.")
            else:
                print("\nPROSBY O PRZEDLUZENIE")
                for i, (czytelnik, ksiazka) in enumerate(prosby, 1):
                    print(f"  {i}. {ksiazka.tytul} ({ksiazka.autor}) -> {czytelnik.login}")

                try:
                    nr = int(input("Numer prosby (0 to anuluj): "))
                    if nr == 0:
                        continue
                    if 1 <= nr <= len(prosby):
                        czytelnik, ksiazka = prosby[nr - 1]
                        odp = input("Zaakceptowac? (t/n): ").strip().lower()
                        if odp == "t":
                            lib.akceptuj_prosbe(czytelnik, ksiazka)
                        elif odp == "n":
                            lib.odrzuc_prosbe(czytelnik, ksiazka)
                        else:
                            print("Nieznana odpowiedz.")
                    else:
                        print("Zly numer.")
                except ValueError:
                    print("Podaj liczbe.")

        elif wybor == "0":
            print("Wylogowano.")
            break

        else:
            print("Zly wybor, sprobuj ponownie.")


# start programu
def main():
    lib = stworz_dane()

    print("BIBLIOTEKA")

    while True:
        print("\nLOGOWANIE")
        login = input("Login (q to wyjscie): ").strip()
        if login == "q":
            print("Do widzenia!")
            break

        haslo = input("Haslo: ").strip()
        uzytkownik = lib.zaloguj(login, haslo)

        if uzytkownik is None:
            print("Bledny login lub haslo!")
            continue

        # wypisuje kto sie zalogowal (uzywa __str__)
        print(f"\nZalogowano jako: {uzytkownik}")

        # inne menu w zaleznosci od roli
        if isinstance(uzytkownik, Reader):
            obsluz_czytelnika(lib, uzytkownik)
        elif isinstance(uzytkownik, Librarian):
            obsluz_bibliotekarza(lib, uzytkownik)


if __name__ == "__main__":
    main()
