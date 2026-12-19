import json
import os

# Nordvik IT-support
# Enkelt saksbehandlingssystem for IT-henvendelser.

FILNAVN = "nordvik_saker.json"

# Alle saker lagres i en liste. Hver sak er en dictionary.
saker = []
neste_saksnummer = 1001  # første sak får nummer 1001

# Enkel admin-kode (prototype). Kun IT-ansvarlig skal kjenne den.
ADMIN_KODE = "1234"

# Gyldige statuser
STATUSER = ["Åpen", "Under behandling", "Løst"]


def lagre_data():
    """Lagrer nåværende saker og neste saksnummer til fil."""
    data = {
        "saker": saker,
        "neste_saksnummer": neste_saksnummer,
    }
    with open(FILNAVN, "w", encoding="utf-8") as fil:
        json.dump(data, fil, indent=4, ensure_ascii=False)

def last_inn_data():
    """Henter lagrede saker og neste saksnummer fra fil ved oppstart."""
    global saker, neste_saksnummer

    if os.path.exists(FILNAVN):
        try:
            with open(FILNAVN, "r", encoding="utf-8") as fil:
                data = json.load(fil)
                saker = data.get("saker", [])
                neste_saksnummer = data.get("neste_saksnummer", 1001)
        except json.JSONDecodeError:
            print("Advarsel: datafilen er tom eller ødelagt. Starter med tom liste.")


def vis_meny():
    """Skriver ut hovedmenyen."""
    print("\nNORDVIK IT-SUPPORT")
    print("1. Registrer ny sak")
    print("2. Vis alle saker")
    print("3. Vis saker etter status")
    print("4. Endre saksstatus (IT-ansvarlig)")
    print("5. Avslutt")
    print("-" * 30)


def registrer_sak():
    """Oppretter en ny sak med unikt saksnummer og status 'Åpen'."""
    global neste_saksnummer

    problem = input("Beskriv problemet kort (f.eks. PC starter ikke): ").strip()
    if problem == "":
        print("Problemet kan ikke være tomt. Saken ble ikke registrert.")
        return

    beskrivelse = input("Utfyllende beskrivelse (kan stå tomt): ").strip()
    kategori = input("Kategori (trykk Enter for 'IT-support'): ").strip()
    if kategori == "":
        kategori = "IT-support"

    sak = {
        "saksnummer": neste_saksnummer,
        "status": "Åpen",
        "kategori": kategori,
        "problem": problem,
        "beskrivelse": beskrivelse,
    }
    saker.append(sak)
    print(f"Sak #{neste_saksnummer} er registrert!")
    neste_saksnummer += 1
    lagre_data()  # Lagrer umiddelbart etter ny sak


def skriv_sak(sak):
    """Skriver ut én sak."""
    print(f"\nSak #{sak['saksnummer']}")
    print(f"|{sak['status']}|")
    print(f"Kategori: {sak['kategori']}")
    print(f"Problem: {sak['problem']}")
    if sak["beskrivelse"] != "":
        print(f"Beskrivelse: {sak['beskrivelse']}")


def vis_alle_saker():
    """Viser alle registrerte saker."""
    if len(saker) == 0:
        print("Ingen saker er registrert ennå.")
        return

    for sak in saker:
        skriv_sak(sak)


def vis_saker_etter_status():
    """Viser bare saker med en valgt status."""
    print("Velg status: 1. Åpen  2. Under behandling  3. Løst")
    valg = input("Valg: ").strip()

    if valg == "1":
        status = "Åpen"
    elif valg == "2":
        status = "Under behandling"
    elif valg == "3":
        status = "Løst"
    else:
        print("Ugyldig valg. Velg 1, 2 eller 3.")
        return

    antall = 0
    for sak in saker:
        if sak["status"] == status:
            skriv_sak(sak)
            antall += 1

    if antall == 0:
        print(f"Ingen saker med status «{status}».")


def finn_sak(saksnummer):
    """Returnerer saken med gitt saksnummer, eller None hvis den ikke finnes."""
    for sak in saker:
        if sak["saksnummer"] == saksnummer:
            return sak
    return None


def endre_status():
    """Lar IT-ansvarlig (med admin-kode) endre status på en sak."""
    kode = input("Admin-kode: ").strip()
    if kode != ADMIN_KODE:
        print("Feil admin-kode. Kun IT-ansvarlig kan endre status.")
        return

    if len(saker) == 0:
        print("Ingen saker å endre.")
        return

    tekst = input("Skriv inn saksnummer: ").strip()

    # Validering: saksnummer må være et heltall
    try:
        saksnummer = int(tekst)
    except ValueError:
        print("Ugyldig saksnummer. Du må skrive et tall.")
        return

    sak = finn_sak(saksnummer)
    if sak is None:
        print(f"Fant ingen sak med nummer {saksnummer}.")
        return

    if sak["status"] == "Løst":
        print(f"Sak #{saksnummer} er allerede løst.")
        return

    print("Ny status: 1. Under behandling  2. Løst")
    valg = input("Valg: ").strip()

    if valg == "1":
        sak["status"] = "Under behandling"
        print(f"Sak #{saksnummer} er satt til «Under behandling».")
        lagre_data()  # Lagrer etter statusendring
    elif valg == "2":
        sak["status"] = "Løst"
        print(f"Sak #{saksnummer} er markert som løst.")
        lagre_data()  # Lagrer etter statusendring
    else:
        print("Ugyldig valg. Statusen ble ikke endret.")


def main():
    """Hovedløkken: laster inn data og viser menyen helt til brukeren avslutter."""
    last_inn_data()
    kjører = True
    while kjører:
        vis_meny()
        valg = input("Velg alternativ: ").strip()

        if valg == "1":
            registrer_sak()
        elif valg == "2":
            vis_alle_saker()
        elif valg == "3":
            vis_saker_etter_status()
        elif valg == "4":
            endre_status()
        elif valg == "5":
            print("Programmet avsluttes. Ha en fin dag!")
            kjører = False
        else:
            print("Ugyldig valg. Velg et tall mellom 1 og 5.")


main()
