import pandas as pd


def schnittoptimierung(lagerlaenge, schnittlaengen):
    schnittlaengen.sort(reverse=True)
    anzahl_bretter = 0
    restlaengen = []
    einteilung = []
    while len(schnittlaengen) > 0:
        anzahl_bretter += 1
        verbleibende_laenge = lagerlaenge
        i = 0
        brett_einteilung = []
        while i < len(schnittlaengen):
            if schnittlaengen[i] <= verbleibende_laenge:
                verbleibende_laenge -= schnittlaengen[i]
                brett_einteilung.append(schnittlaengen.pop(i))
            else:
                i += 1
        restlaengen.append(verbleibende_laenge)
        einteilung.append(brett_einteilung)
    return anzahl_bretter, restlaengen, einteilung


def restlaengen_ausgabe(restlaengen):
    rest_dict = {}
    for rest in restlaengen:
        if rest in rest_dict:
            rest_dict[rest] += 1
        else:
            rest_dict[rest] = 1
    ausgabe = []
    for rest, anzahl in rest_dict.items():
        if anzahl > 1:
            ausgabe.append(f"{anzahl} * {rest}")
        else:
            ausgabe.append(str(rest))
    return ', '.join(ausgabe)


def parse_schnittlaengen_eingabe(schnittlaengen_eingabe):
    schnittlaengen = []
    for eintrag in schnittlaengen_eingabe.split():
        if '*' in eintrag:
            teile = eintrag.split('*')
            if len(teile) != 2:
                raise ValueError(f"Ungültiges Format: '{eintrag}'")
            anzahl, laenge = map(int, teile)
            if anzahl <= 0 or laenge <= 0:
                raise ValueError("Anzahl und Länge müssen größer als 0 sein.")
            schnittlaengen.extend([laenge] * anzahl)
        else:
            laenge = int(eintrag)
            if laenge <= 0:
                raise ValueError("Längen müssen größer als 0 sein.")
            schnittlaengen.append(laenge)

    if not schnittlaengen:
        raise ValueError("Keine gültigen Schnittlängen eingegeben.")

    return schnittlaengen


def lagerlaenge_einlesen():
    while True:
        try:
            lagerlaenge = int(input("Bitte gib die Lagerlänge ein: "))
            if lagerlaenge <= 0:
                print("Die Lagerlänge muss größer als 0 sein.")
                continue
            return lagerlaenge
        except ValueError:
            print("Ungültige Eingabe. Bitte eine ganze Zahl eingeben.")


def schnittlaengen_einlesen():
    while True:
        einlese_option = input(
            "Möchtest du die Schnittlängen aus einer Excel-Datei einlesen (E) oder manuell eingeben (M)? "
        ).strip().upper()

        if einlese_option == 'E':
            dateipfad = input("Bitte gib den Pfad zur Excel-Datei an: ").strip()
            try:
                df = pd.read_excel(dateipfad)
                erforderliche_spalten = {'stk', 'laenge'}
                if not erforderliche_spalten.issubset(df.columns):
                    print("Excel-Datei muss die Spalten 'stk' und 'laenge' enthalten.")
                    continue

                schnittlaengen = []
                for _, row in df.iterrows():
                    anzahl = int(row['stk'])
                    laenge = int(row['laenge'])
                    if anzahl <= 0 or laenge <= 0:
                        raise ValueError("Werte in Excel müssen größer als 0 sein.")
                    schnittlaengen.extend([laenge] * anzahl)

                if not schnittlaengen:
                    print("Die Excel-Datei enthält keine gültigen Schnittlängen.")
                    continue
                return schnittlaengen
            except Exception as exc:
                print(f"Fehler beim Einlesen der Excel-Datei: {exc}")
                print("Bitte versuche es erneut.")
        elif einlese_option == 'M':
            schnittlaengen_eingabe = input(
                "Bitte gib die Schnittlängen ein (z.B. '3*400 250 2*100'): "
            )
            try:
                return parse_schnittlaengen_eingabe(schnittlaengen_eingabe)
            except ValueError as exc:
                print(f"Ungültige Eingabe: {exc}")
                print("Bitte versuche es erneut.")
        else:
            print("Bitte nur 'E' oder 'M' eingeben.")


# Führe die Schnittoptimierung durch
lagerlaenge = lagerlaenge_einlesen()
schnittlaengen = schnittlaengen_einlesen()
anzahl_stangen, restlaengen, einteilung = schnittoptimierung(lagerlaenge, schnittlaengen)

# Gebe die Ergebnisse aus
print("Anzahl der benötigten Stangen:", anzahl_stangen)
print("Restlängen:", restlaengen_ausgabe(restlaengen))

gesamtlaenge = anzahl_stangen * lagerlaenge
rest_in_prozent = sum(restlaengen) / gesamtlaenge * 100
print(f"Restlängen in Prozent zur Gesamtlänge: {rest_in_prozent:.2f}%")

print("Einteilung der Zuschnitte auf die Stangen:")
for i, brett_einteilung in enumerate(einteilung):
    print(f"Stange {i + 1}: {brett_einteilung}")
