# lees challenge 5 in Canvas voor de opdracht

# Bestelmenu voor een eetcafé

# Menu met gerechten en prijzen
menu = {
    "pizza": 8.50,
    "pasta": 7.25,
    "salade": 6.00,
    "soep": 4.50
}

# Functie om het menu te tonen
def toon_menu():
    print("------ MENU ------")
    for gerecht, prijs in menu.items():
        print(gerecht, "-", "€", prijs)
    print("------------------")

# Functie om bestelling op te nemen
def neem_bestelling_op():
    bestelling = {}
    while True:
        keuze = input("Wat wilt u bestellen?").lower()
        print("Ben je klaar met je bestelling type klaar : ")
        if keuze == "klaar":
            break
        elif keuze in menu:
            if keuze in bestelling:
                bestelling[keuze] += 1
            else:
                bestelling[keuze] = 1
        else:
            print(f"'{keuze}' staat niet op het menu!")
    return bestelling

# Functie om totaal te berekenen
def bereken_totaal(bestelling):
    print("\n---- UW REKENING ----")
    totaal = 0
    for gerecht, aantal in bestelling.items():
        prijs = menu[gerecht] * aantal
        totaal += prijs
        print(f"{gerecht} x{aantal} - €{prijs:.2f}")
    print("----------------------")
    print(f"Totaal: €{totaal:.2f}")
    print("----------------------")

# Main functie
def main():
    toon_menu()
    bestelling = neem_bestelling_op()
    bereken_totaal(bestelling)

main()
