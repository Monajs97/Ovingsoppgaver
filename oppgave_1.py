def skriv_skillelinje():
    print("-" * 20)

def skriv_velkomst():
    print("Velkommen til oss!")
    print("Håper du får en fin opplevelse!")

def skriv_meny():
    skriv_skillelinje()
    print("--- Meny ---")
    print("1. Pizza")
    print("2. Burger")
    print("3. Salat")
    skriv_skillelinje()

skriv_velkomst()
skriv_meny()

# --- Refleksjon ---
# 1. I steg 1, ble den ikke kjørt for vi hadde ikke definert funksjonen 
# 2. Forskjellen på å definere funksjonen og å kalle på den, er at å definere
# funksjonen betyr at vi lager funksjonen og hva den skal gjør, mens å kalle på den betyr at den blir utført.
# 3. Feilmeldingen i steg 4 sa: name 'skriv_meny' is not defined. Selvom vi hadde definert funksjonen, så ville den ikke skrive den da 'skriv_meny' sto over definisjonen. 
# siden den sto over, ville den ikke kjøre den, fordi python leser koden fra toppen og ned. Den måtte derfor flyttes ned under definisjonen.
# Det kan være nyttig å samle kode i en prosedyre i stedet for å skrive de  samme print - linjene flere ganger fordi det gjør koden ryddigere og lettere å lese. 
# det gjør det også lettere å endre koden.